import logging
import queue
import threading
import time
from datetime import datetime as dt

from dateutil.relativedelta import relativedelta as rd

from .consumer import Consumer
from .main import Interval, TvDatafeed
from .seis import Seis

logger = logging.getLogger(__name__)

RETRY_LIMIT = 50  # max retries to get valid data from TradingView


class TvDatafeedLive(TvDatafeed):
    """                 
    Retrieve historic and live ticker data from TradingView.
    
    User can add multiple symbol-exchange-interval sets (called Seis)
    to live feed monitoring list. For each Seis the user can add one
    or multiple callback functions (Consumers). Monitoring means that 
    once any of those symbols have a new data bar available in 
    TradingView then those bars will be retrieve and passed as an 
    argument to the each callback function registered for that Seis.
    The user can also collect historic data either while live feed
    is running or not.
    
    Parameters
    ----------
    username : str, optional
        TradingView username (default None)
    password : str, optional
        TradingView password (default None)
    
    Methods
    -------
    new_seis(symbol, exchange, interval, timeout)
        Create and add new Seis to live feed
    del_seis(seis, timeout)
        Remove Seis from live feed
    new_consumer(seis, callback, timeout)
        Create a new consumer for Seis with provided callback
    del_consumer(consumer, timeout)
        Remove the consumer from Seis consumers list
    get_hist(symbol, exchange, interval, n_bars, fut_contract, extended_session, timeout)
        Get historic ticker data
    del_tvdatafeed
        Stop and delete this object
    """
    
    class _SeisesAndTrigger(dict):
        # Internal class to contain an array of Seis objects
        # and to manage/track their interval update times
        def __init__(self):
            super().__init__()
            
            self._trigger_quit=False
            self._trigger_dt=None
            self._trigger_interrupt=threading.Event()
            
            # time periods available in TradingView 
            self._timeframes={"1":rd(minutes=1), "3":rd(minutes=3), "5":rd(minutes=5), \
                             "15":rd(minutes=15), "30":rd(minutes=30), "45":rd(minutes=45), \
                             "1H":rd(hours=1), "2H":rd(hours=2), "3H":rd(hours=3), "4H":rd(hours=4), \
                             "1D":rd(days=1), "1W":rd(weeks=1), "1M":rd(months=1)}
        
        def _next_trigger_dt(self):
            # Get the next closest expiry datetime
            if not self.values(): # if Seis list is empty
                return None
            
            interval_dt_list=[]
            for values in self.values():
                interval_dt_list.append(values[1])
            
            interval_dt_list.sort()

            return interval_dt_list[0]

        def get_seis(self, symbol, exchange, interval):
            # Returns Seis object listed in SAT based on
            # symbol, exchange and interval. If not listed then 
            # None is returned
            for seis in self:
                if seis.symbol==symbol and seis.exchange==exchange and seis.interval==interval:
                    return seis
            
            return None
            
        @staticmethod
        def _as_utc_naive(value):
            if value is None:
                return None
            if hasattr(value, "to_pydatetime"):
                value = value.to_pydatetime()
            if getattr(value, "tzinfo", None) is not None:
                try:
                    from datetime import timezone

                    return value.astimezone(timezone.utc).replace(tzinfo=None)
                except Exception:
                    return value.replace(tzinfo=None)
            return value

        def wait(self):
            # Wait until next interval(s) expire.
            # Returns True after waiting (even if interrupted by a schedule change).
            # Returns False only when interrupted for shutdown.
            if not self._trigger_quit:
                self._trigger_interrupt.clear()

            self._trigger_dt = self._as_utc_naive(self._next_trigger_dt())

            while True:
                if self._trigger_dt is None:
                    return not self._trigger_quit
                wait_time = self._trigger_dt - dt.utcnow()
                wait_seconds = max(wait_time.total_seconds(), 0)

                interrupted = self._trigger_interrupt.wait(wait_seconds)
                if interrupted and self._trigger_quit:
                    return False
                if not interrupted:
                    self._trigger_interrupt.clear()
                    break
                # interrupted by schedule change; recompute trigger
                self._trigger_interrupt.clear()
                self._trigger_dt = self._as_utc_naive(self._next_trigger_dt())

            return True
            
        def get_expired(self):
            # Return expired intervals and advance their next expiry.
            expired_intervals = []
            now = dt.utcnow()
            for interval, values in self.items():
                expiry = self._as_utc_naive(values[1])
                if expiry is not None and now >= expiry:
                    expired_intervals.append(interval)
                    values[1] = expiry + self._timeframes[interval]
            return expired_intervals
        
        def quit(self):
            # interrupt waiting and return False - breaks the loop
            self._trigger_quit=True
            self._trigger_interrupt.set()
        
        def clear(self):
            # clear the list of interval groups and Seises
            raise NotImplementedError
        
        def append(self, seis, update_dt=None):
            # append new Seis instance into list
            if self: # if empty then reset flags
                self._trigger_quit=False
                self._trigger_interrupt.clear()
                
            if seis.interval.value in self.keys(): # interval group already exists
                super().__getitem__(seis.interval.value)[0].append(seis)
            else: # new interval group needs to be created
                if update_dt is None:
                    raise ValueError("Missing update datetime for new interval group")
                else:
                    update_dt = self._as_utc_naive(update_dt) + self._timeframes[seis.interval.value]
                    self.__setitem__(seis.interval.value, [[seis], update_dt])
                    
                    if (trigger_dt := self._next_trigger_dt()) != self._trigger_dt: # if new interval group expiry is sooner than current expiry being waited on
                        self._trigger_dt=trigger_dt
                        self._trigger_interrupt.set()
           
        def discard(self, seis):
            # remove Seis instance from the list
            if seis not in self:
                raise KeyError("No such Seis in the list")
            else:
                super().__getitem__(seis.interval.value)[0].remove(seis)
                if not super().__getitem__(seis.interval.value)[0]: # if interval group now empty then remove it
                    self.pop(seis.interval.value)    
                    
                    if ((trigger_dt := self._next_trigger_dt()) != self._trigger_dt) and (self._trigger_quit is False): # if interval group expiry dt was being waited on and havent quit
                        self._trigger_dt=trigger_dt
                        self._trigger_interrupt.set()
            
        def intervals(self):
            # return list of interval groups
            return self.keys()
        
        def __getitem__(self, interval_key):
            return super().__getitem__(interval_key)[0]
        
        def __iter__(self):
            seises_list=[]
            
            for seis_list in super().values():
                seises_list+=seis_list[0]
            
            return seises_list.__iter__()
        
        def __contains__(self, seis):
            for seis_list in super().values():
                if seis in seis_list[0]:
                    return True
            
            return False
    
    def __init__(self, username=None, password=None, proxies=None):
        super().__init__(username, password, proxies=proxies)

        self._lock = threading.Lock()
        self._main_thread = None
        self._sat = self._SeisesAndTrigger()
    
    def _args_invalid(self, symbol, exchange):
        """Return True when the symbol/exchange pair is not listed on TradingView."""
        result_list = self.search_symbol(symbol, exchange)
        if not result_list:
            return True

        wanted_symbol = str(symbol).upper()
        wanted_exchange = str(exchange).upper()
        for item in result_list:
            item_symbol = str(item.get("symbol", "")).upper()
            item_exchange = str(item.get("exchange", "")).upper()
            item_exchange_id = str(item.get("exchange_id", "")).upper()
            if item_symbol == wanted_symbol and wanted_exchange in {
                item_exchange,
                item_exchange_id,
            }:
                return False

        return True
    
    def new_seis(self, symbol, exchange, interval, timeout=-1): 
        '''
        Create and add new Seis to live feed
        
        The user must provide symbol, exchange and interval 
        values based on which a new Seis instance will be 
        created and added into live feed.
        Timeout value can be used to specify maximum wait time
        for the method to return.
        
        Parameters
        ----------
        symbol : str 
            ticker string for symbol
        exchange : str
            exchange where symbol is listed
        interval : tvDatafeed.Interval
            chart interval
        
        timeout : int, optional
            maximum time to wait in seconds for return, default
            is -1 (blocking)
            
        Returns
        ----------
        Seis
            If such Seis already existed then that will
            be rteurned, otherwise new will be created.
            If timeout was specified and expired then 
            False will be returned.
        
        Raises
        ----------
        ValueError
            If provided symbol and exchange combination is
            not listed on TradingView
        '''
        if self._args_invalid(symbol, exchange):
            raise ValueError("Provided symbol and exchange combination is not listed in TradingView")
        
        if seis := self._sat.get_seis(symbol, exchange, interval): # if Seis with such parameters already exists then simply return that
            return seis
        
        new_seis = Seis(symbol, exchange, interval)
        
        if self._lock.acquire(timeout=timeout) is False:
            return False
        
        new_seis.tvdatafeed=self
        
        # if this seis is already in list 
        if new_seis in self._sat:
            return self._sat.get_seis(symbol, exchange, interval)
        
        # add to interval group - if interval group does not exists then create one
        interval_key=new_seis.interval.value
        if interval_key not in self._sat.intervals():
            # get last bar update datetime value for the Seis
            ticker_data=super().get_hist(new_seis.symbol, new_seis.exchange, new_seis.interval, n_bars=2) # get ticker data bar for this symbol from TradingView
            update_dt=ticker_data.index.to_pydatetime()[0] # extract datetime of when this bar was produced/released
            # append this seis into SAT
            self._sat.append(new_seis, update_dt)
        else:
            self._sat.append(new_seis)
        
        self._lock.release()
        
        if self._main_thread is None: # if main thread is not running then start 
            self._main_thread = threading.Thread(name="main_loop", target=self._main_loop)
            self._main_thread.start() 
        
        return new_seis
        
    def del_seis(self, seis, timeout=-1):
        '''
        Remove Seis from live feed
        
        Parameters
        ----------
        seis : Seis
            Seis object to be removed
        timeout : int, optional
            maximum time to wait in seconds for return, default
            is -1 (blocking)
        
        Returns
        -------
        boolean
            True if successful, False if timed out.
        
        Raises
        ----------
        ValueError
            If Seis does not exist in live feed (has not been added)
        '''
        if seis not in self._sat:
            raise ValueError("Seis is not listed")
        
        if self._lock.acquire(timeout=timeout) is False:
            return False
        # close all the callback threads for this Seis
        for consumer in seis.get_consumers():
            consumer.put(None) # None signals closing for the callback thread
                
        # remove Seis from MAR list
        self._sat.discard(seis)
        del seis.tvdatafeed
        
        # if SAT list empty now then close down main loop
        if not self._sat:
            self._sat.quit()
        
        self._lock.release()
        
        return True
    
    def new_consumer(self, seis, callback, timeout=-1):
        '''
        Create a new Consumer for this Seis with provided callback
        
        Parameters
        ----------
        seis : Seis
            Seis object for which the Consumer object is created
        callback : func
            Callback function to be called when Seis has new data
        timeout : int, optional
            maximum time to wait in seconds for return, default
            is -1 (blocking)
        
        Returns
        ----------
        Consumer
            Contains reference to provided Seis and callback function.
            If timeout was specified and expired then False will be 
            returned.
            
        Raises
        ----------
        ValueError
            If Seis does not exist in live feed (has not been added)
        '''
        if seis not in self._sat:
            raise ValueError("Seis is not listed")
        
        # new consumer to hold callback related info
        consumer = Consumer(seis, callback)
        if self._lock.acquire(timeout=timeout) is False:
            return False
        seis.add_consumer(consumer)     
        consumer.start()  
        self._lock.release()
        
        return consumer 
    
    def del_consumer(self, consumer, timeout=-1): 
        '''
        Remove the consumer from Seis consumers list
        
        Parameters
        ----------
        consumer : Consumer
            Consumer to be removed
        timeout : int, optional
            maximum time to wait in seconds for return, default
            is -1 (blocking)
        
        Returns
        -------
        boolean
            True if successful, False if timed out.
        '''
        if self._lock.acquire(timeout=timeout) is False:
            return False
        consumer.seis.pop_consumer(consumer)
        consumer.stop()
        self._lock.release()
        
        return True
        
    def _main_loop(self):
        # Main thread to return ticker data
        #
        # Retrieve symbol data in an infinite while loop. The while
        # loop expression will wait until next symbol that is 
        # monitored for will have new data available and return True.
        # If the user removes all Seises or calls del_tvdatafeed() 
        # then waiting will be interupted and returns False in which
        # case first all the consumer threads are closed and then this 
        # main thread is closed. Once wait() method returns then we
        # get a list of intervals which were under monitor and have 
        # expired. We loop through every Seis which has that 
        # interval and retrieve new data and push it into all the 
        # consumer threads that are added for that particular Seis.
        #
        # If fail to retrieve data then retry up to RETRY_LIMIT times 
        # and if still fail then log the event (critical) and close
        # down the consumer threads and the main loop itself.
        
        while self._sat.wait(): # waits until soonest expiry and returns True; returns False if closed                     
            with self._lock:
                for interval in self._sat.get_expired(): # returns a list of intervals that have expired
                    for seis in self._sat[interval]: # go through all the seises in this interval group 
                        data = None
                        for _ in range(0, RETRY_LIMIT):  # retry up to RETRY_LIMIT times
                            data = super().get_hist(
                                seis.symbol,
                                seis.exchange,
                                interval=seis.interval,
                                n_bars=2,
                            )  # 2 bars: [closed, currently open]
                            if data is not None and len(data) >= 2:
                                if seis.is_new_data(data):
                                    data = data.drop(labels=data.index[1])
                                    break

                            time.sleep(0.1)
                        else:
                            self._sat.quit()
                            logger.critical(
                                "Failed to retrieve new data from TradingView for %s:%s (%s)",
                                seis.exchange,
                                seis.symbol,
                                seis.interval.value,
                            )
                            data = None

                        if data is not None:
                            for consumer in seis.get_consumers():
                                consumer.put(data)
        
        # send a shutdown signal to all the callback threads
        with self._lock:
            for seis in self._sat:
                for consumer in seis.get_consumers():
                    seis.pop_consumer(consumer)
                    consumer.stop()
                
                self._sat.discard(seis)
                
            self._main_thread = None
    
    def get_hist(
        self,
        symbol: str,
        exchange: str = "NSE",
        interval: Interval = Interval.in_daily,
        n_bars: int = 10,
        fut_contract: int = None,
        extended_session: bool = False,
        timeout=-1,
        timezone: str = "UTC",
        align_daily_to_trading_day: bool = True,
        open_interest: bool = False,
        include_oi: bool = None,
        include_open_interest: bool = None,
        oi: bool = None,
        **kwargs,
    ):
        """
        Get historical data.

        This wraps :meth:`TvDatafeed.get_hist` with a lock so it is safe to
        call while the live feed is running. All timezone/open-interest
        options supported by ``TvDatafeed.get_hist`` are accepted and passed
        through.
        """
        if self._lock.acquire(timeout=timeout) is False:
            return False
        try:
            data = super().get_hist(
                symbol=symbol,
                exchange=exchange,
                interval=interval,
                n_bars=n_bars,
                fut_contract=fut_contract,
                extended_session=extended_session,
                timezone=timezone,
                align_daily_to_trading_day=align_daily_to_trading_day,
                open_interest=open_interest,
                include_oi=include_oi,
                include_open_interest=include_open_interest,
                oi=oi,
                **kwargs,
            )
        finally:
            self._lock.release()

        return data
       
    def __del__(self):
        with self._lock:
            self._sat.quit() #shutdown the main_loop
        
        # wait until all threads are closed down - they are closed in the main_loop
        if self._main_thread is not None:
            self._main_thread.join() 
    
    def del_tvdatafeed(self): 
        '''
        Stop and delete this object
        '''
        if self._main_thread is not None:
            self.__del__()  
        


__all__ = ['TvDatafeedLive']
