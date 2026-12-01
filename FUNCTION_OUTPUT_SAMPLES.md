# Function Output Samples

Generated after fixes and live/non-live tests.

## Metadata

### __version__

```text
2.3.4
```

### Exports

```text
{
  "TvDatafeed": "tvDatafeed.main.TvDatafeed",
  "TvDatafeedLive": "tvDatafeed.datafeed.TvDatafeedLive",
  "Seis": "tvDatafeed.seis.Seis",
  "Consumer": "tvDatafeed.consumer.Consumer",
  "Interval": "tvDatafeed.main.Interval"
}
```


## search_symbol

### search_symbol("XAUUSD","BLACKBULL")[:2]

```text
[
  {
    "symbol": "XAUUSD",
    "full_name": "BLACKBULL:XAUUSD",
    "description": "Gold vs US-Dollar",
    "exchange": "BlackBull Markets",
    "exchange_id": "BLACKBULL",
    "type": "commodity",
    "country": null,
    "currency_code": "USD",
    "typespecs": [
      "cfd"
    ],
    "provider_id": "blackbullmarkets",
    "found_by_isin": false,
    "found_by_cusip": false,
    "currency-logoid": "country/US",
    "logoid": "metal/gold",
    "logo": {
      "style": "single",
      "logoid": "metal/gold"
    },
    "source_logoid": "source/BLACKBULL",
    "source2": {
      "id": "BLACKBULL",
      "name": "BlackBull Markets",
      "description": "BlackBull Markets"
    },
    "source_id": "BLACKBULL",
    "prefix": "BLACKBULL"
  },
  {
    "symbol": "GOLD.F",
    "full_name": "BLACKBULL:GOLD.F",
    "description": "Gold (Futures)",
    "exchange": "BlackBull Markets",
    "exchange_id": "BLACKBULL",
    "type": "commodity",
    "country": null,
    "currency_code": "USD",
    "typespecs": [
      "cfd"
    ],
    "provider_id": "blackbullmarkets",
    "found_by_isin": false,
    "found_by_cusip": false,
    "currency-logoid": "country/US",
    "logoid": "metal/gold",
    "logo": {
      "style": "single",
      "logoid": "metal/gold"
    },
    "source_logoid": "source/BLACKBULL",
    "source2": {
      "id": "BLACKBULL",
      "name": "BlackBull Markets",
      "description": "BlackBull Markets"
    },
    "source_id": "BLACKBULL",
    "prefix": "BLACKBULL"
  }
]
```

### search_symbol("gold", type="commodity", limit=3)

```text
[
  {
    "symbol": "GOLD",
    "full_name": "TVC:GOLD",
    "description": "Gold",
    "exchange": "TVC",
    "exchange_id": "TVC",
    "type": "commodity",
    "country": null,
    "currency_code": "USD",
    "typespecs": [
      "cfd"
    ],
    "provider_id": "tvc",
    "found_by_isin": false,
    "found_by_cusip": false,
    "currency-logoid": "country/US",
    "logoid": "metal/gold",
    "logo": {
      "style": "single",
      "logoid": "metal/gold"
    },
    "source_logoid": "provider/tvc",
    "source2": {
      "id": "TVC",
      "name": "TVC",
      "description": "TVC"
    },
    "source_id": "TVC"
  },
  {
    "symbol": "XAUUSD",
    "full_name": "FX_IDC:XAUUSD",
    "description": "GOLD / U.S. DOLLAR",
    "exchange": "ICE",
    "exchange_id": "FX_IDC",
    "type": "commodity",
    "country": null,
    "currency_code": "USD",
    "typespecs": [
      "cfd"
    ],
    "provider_id": "ice",
    "found_by_isin": false,
    "found_by_cusip": false,
    "currency-logoid": "country/US",
    "logoid": "metal/gold",
    "logo": {
      "style": "single",
      "logoid": "metal/gold"
    },
    "source_logoid": "provider/ice",
    "source2": {
      "id": "FX_IDC",
      "name": "ICE",
      "description": "ICE"
    },
    "source_id": "FX_IDC",
    "prefix": "FX_IDC"
  },
  {
    "symbol": "XAUUSD",
    "full_name": "VANTAGE:XAUUSD",
    "description": "Gold US Dollar",
    "exchange": "Vantage",
    "exchange_id": "VANTAGE",
    "type": "commodity",
    "country": null,
    "currency_code": "USD",
    "typespecs": [
      "cfd"
    ],
    "provider_id": "vantagefx",
    "found_by_isin": false,
    "found_by_cusip": false,
    "currency-logoid": "country/US",
    "logoid": "metal/gold",
    "logo": {
      "style": "single",
      "logoid": "metal/gold"
    },
    "source_logoid": "source/VANTAGE",
    "source2": {
      "id": "VANTAGE",
      "name": "Vantage Global Prime",
      "description": "Vantage Global Prime"
    },
    "source_id": "VANTAGE",
    "prefix": "VANTAGE"
  }
]
```


## search_futures / categories

### search_futures("CL", exchange="NYMEX", limit=2)

```text
[
  {
    "symbol": "CL",
    "full_name": "NYMEX:CL",
    "description": "Crude Oil Futures",
    "exchange": "NYMEX",
    "exchange_id": "NYMEX",
    "type": "futures",
    "country": "US",
    "currency_code": "USD",
    "typespecs": [],
    "provider_id": "ice",
    "found_by_isin": false,
    "found_by_cusip": false,
    "currency-logoid": "country/US",
    "logoid": "crude-oil",
    "logo": {
      "style": "single",
      "logoid": "crude-oil"
    },
    "source_logoid": "source/NYMEX",
    "source2": {
      "id": "NYMEX",
      "name": "NYMEX",
      "description": "NYMEX"
    },
    "source_id": "NYMEX",
    "contracts": [
      {
        "symbol": "CL1!",
        "source_logoid": "source/NYMEX",
        "typespecs": [
          "continuous",
          "synthetic"
        ]
      },
      {
        "symbol": "CL2!",
        "source_logoid": "source/NYMEX",
        "typespecs": [
          "continuous",
          "synthetic"
        ]
      },
      {
        "symbol": "CLF2027",
        "source_logoid": "source/NYMEX",
        "description": "Jan 2027"
      },
      {
        "symbol": "CLG2027",
        "source_logoid": "source/NYMEX",
        "description": "Feb 2027"
      },
      {
        "symbol": "CLH2027",
        "source_logoid": "source/NYMEX",
        "description": "Mar 2027"
      },
      {
        "symbol": "CLJ2027",
        "source_logoid": "source/NYMEX",
        "description": "Apr 2027"
      },
      {
        "symbol": "CLK2027",
        "source_logoid": "source/NYMEX",
        "description": "May 2027"
      },
      {
        "symbol": "CLM2027",
        "source_logoid": "source/NYMEX",
        "description": "Jun 2027"
      },
      {
        "symbol": "CLN2027",
        "source_logoid": "source/NYMEX",
        "description": "Jul 2027"
      },
      {
        "symbol": "CLQ2027",
        "source_logoid": "source/NYMEX",
        "description": "Aug 2027"
      },
      {
        "symbol": "CLU2027",
        "source_logoid": "source/NYMEX",
        "description": "Sep 2027"
      },
      {
        "symbol": "CLV2027",
        "source_logoid": "source/NYMEX",
        "description": "Oct 2027"
      },
      {
        "symbol": "CLX2027",
        "source_logoid": "source/NYMEX",
        "description": "Nov 2027"
      },
      {
        "symbol": "CLZ2027",
        "source_logoid": "source/NYMEX",
        "description": "Dec 2027"
      },
      {
        "symbol": "CLF2028",
        "source_logoid": "source/NYMEX",
        "description": "Jan 2028"
      },
      {
        "symbol": "CLG2028",
        "source_logoid": "source/NYMEX",
        "description": "Feb 2028"
      },
      {
        "symbol": "CLH2028",
        "source_logoid": "source/NYMEX",
        "description": "Mar 2028"
      },
      {
        "symbol": "CLJ2028",
        "source_logoid": "source/NYMEX",
        "description": "Apr 2028"
      },
      {
        "symbol": "CLK2028",
        "source_logoid": "source/NYMEX",
        "description": "May 2028"
      },
      {
        "symbol": "CLM2028",
        "source_logoid": "source/NYMEX",
        "description": "Jun 2028"
      },
      {
        "symbol": "CLN2028",
        "source_logoid": "source/NYMEX",
        "description": "Jul 2028"
      },
      {
        "symbol": "CLQ2028",
        "source_logoid": "source/NYMEX",
        "description": "Aug 2028"
      },
      {
        "symbol": "CLU2028",
        "source_logoid": "source/NYMEX",
        "description": "Sep 2028"
      },
      {
        "symbol": "CLV2028",
        "source_logoid": "source/NYMEX",
        "description": "Oct 2028"
      },
      {
        "symbol": "CLX2028",
        "source_logoid": "source/NYMEX",
        "description": "Nov 2028"
      },
      {
        "symbol": "CLZ2028",
        "source_logoid": "source/NYMEX",
        "description": "Dec 2028"
      },
      {
        "symbol": "CLF2029",
        "source_logoid": "source/NYMEX",
        "description": "Jan 2029"
      },
      {
        "symbol": "CLG2029",
        "source_logoid": "source/NYMEX",
        "description": "Feb 2029"
      },
      {
        "symbol": "CLH2029",
        "source_logoid": "source/NYMEX",
        "description": "Mar 2029"
      },
      {
        "symbol": "CLJ2029",
        "source_logoid": "source/NYMEX",
        "description": "Apr 2029"
      },
      {
        "symbol": "CLK2029",
        "source_logoid": "source/NYMEX",
        "description": "May 2029"
      },
      {
        "symbol": "CLM2029",
        "source_logoid": "source/NYMEX",
        "description": "Jun 2029"
      },
      {
        "symbol": "CLN2029",
        "source_logoid": "source/NYMEX",
        "description": "Jul 2029"
      },
      {
        "symbol": "CLQ2029",
        "source_logoid": "source/NYMEX",
        "description": "Aug 2029"
      },
      {
        "symbol": "CLU2029",
        "source_logoid": "source/NYMEX",
        "description": "Sep 2029"
      },
      {
        "symbol": "CLV2029",
        "source_logoid": "source/NYMEX",
        "description": "Oct 2029"
      },
      {
        "symbol": "CLX2029",
        "source_logoid": "source/NYMEX",
        "description": "Nov 2029"
      },
      {
        "symbol": "CLZ2029",
        "source_logoid": "source/NYMEX",
        "description": "Dec 2029"
      },
      {
        "symbol": "CLF2030",
        "source_logoid": "source/NYMEX",
        "description": "Jan 2030"
      },
      {
        "symbol": "CLG2030",
        "source_logoid": "source/NYMEX",
        "description": "Feb 2030"
      },
      {
        "symbol": "CLH2030",
        "source_logoid": "source/NYMEX",
        "description": "Mar 2030"
      },
      {
        "symbol": "CLJ2030",
        "source_logoid": "source/NYMEX",
        "description": "Apr 2030"
      },
      {
        "symbol": "CLK2030",
        "source_logoid": "source/NYMEX",
        "description": "May 2030"
      },
      {
        "symbol": "CLM2030",
        "source_logoid": "source/NY
... [truncated]
```

### search_futures(category="energy", exchange="NYMEX", limit=2)

```text
[
  {
    "symbol": "231!",
    "full_name": "NYMEX:231!",
    "description": "NY Harbor ULSD Last Day Financial Futures",
    "exchange": "NYMEX",
    "exchange_id": "NYMEX",
    "type": "futures",
    "country": null,
    "currency_code": "USD",
    "typespecs": [
      "continuous",
      "synthetic"
    ],
    "provider_id": null,
    "product": "Commodity/Energy/Oil/Refined",
    "category": "energy",
    "categories": [
      "energy"
    ],
    "logoid": "diesel",
    "close": 3.5912,
    "change": -2.285589899869385,
    "continuous": true
  },
  {
    "symbol": "261!",
    "full_name": "NYMEX:261!",
    "description": "Crude Oil Last Day Financial Futures",
    "exchange": "NYMEX",
    "exchange_id": "NYMEX",
    "type": "futures",
    "country": null,
    "currency_code": "USD",
    "typespecs": [
      "continuous",
      "synthetic"
    ],
    "provider_id": null,
    "product": "Commodity/Energy/Oil/CrudeOil/WTI",
    "category": "energy",
    "categories": [
      "energy"
    ],
    "logoid": "crude-oil",
    "close": 82.4,
    "change": -0.8184882041405784,
    "continuous": true
  }
]
```

### list_futures_categories()

```text
[
  {
    "id": "single_stock",
    "product": "Financial/Equity",
    "en": "Single stock",
    "label": "Single stock",
    "aliases": [
      "single stock",
      "single stocks",
      "single stock futures",
      "single_stock",
      "single-stock",
      "stock",
      "stocks",
      "share",
      "shares",
      "equity",
      "equities"
    ]
  },
  {
    "id": "world_indices",
    "product": "Financial/Index",
    "en": "World indices",
    "label": "World indices",
    "aliases": [
      "world indices",
      "world index",
      "world_indices",
      "indices",
      "indexes",
      "index",
      "stock index",
      "stock indices"
    ]
  },
  {
    "id": "currencies",
    "product": "Financial/Currency",
    "en": "Currencies",
    "label": "Currencies",
    "aliases": [
      "currencies",
      "currency",
      "forex",
      "fx",
      "currency futures"
    ]
  },
  {
    "id": "interest_rates",
    "product": "Financial/InterestRate",
    "en": "Interest rates",
    "label": "Interest rates",
    "aliases": [
      "interest rates",
      "interest rate",
      "rates",
      "rate",
      "yield",
      "yields",
      "interest_rates",
      "interest-rates"
    ]
  },
  {
    "id": "energy",
    "product": "Commodity/Energy",
    "en": "Energy",
    "label": "Energy",
    "aliases": [
      "energy",
      "oil",
      "crude",
      "crude oil",
      "gas",
      "natural gas",
      "gasoline",
      "electricity",
      "coal"
    ]
  },
  {
    "id": "agriculture",
    "product": "Commodity/Agriculture",
    "en": "Agriculture",
    "label": "Agriculture",
    "aliases": [
      "agriculture",
      "agricultural",
      "agri",
      "farming"
    ]
  },
  {
    "id": "metals",
    "product": "Commodity/Metals",
    "en": "Metals",
    "label": "Metals",
    "aliases": [
      "metals",
      "metal",
      "metals futures"
    ]
  },
  {
    "id": "weather",
    "product": "Commodity/Weather",
    "en": "Weather",
    "label": "Weather",
    "aliases": [
      "weather",
      "weather futures",
      "temperature"
    ]
  },
  {
    "id": "building_materials",
    "product": "Commodity/BuildingMaterials",
    "en": "Building materials",
    "label": "Building materials",
    "aliases": [
      "building materials",
      "building material",
      "construction",
      "lumber",
      "timber",
      "building_materials",
      "building-materials"
    ]
  },
  {
    "id": "chemicals",
    "product": "Commodity/Chemicals",
    "en": "Chemicals",
    "label": "Chemicals",
    "aliases": [
      "chemicals",
      "chemical",
      "chemical futures"
    ]
  }
]
```

### FUTURES_CATEGORIES keys

```text
[
  "single_stock",
  "world_indices",
  "currencies",
  "interest_rates",
  "energy",
  "agriculture",
  "metals",
  "weather",
  "building_materials",
  "chemicals"
]
```


## TvDatafeed

### tv.get_hist("XAUUSD","BLACKBULL", Interval.in_daily, n_bars=5)

```text
                                     symbol     open     high      low    close    volume
datetime                                                                                 
2026-11-25 23:00:00+00:00  BLACKBULL:XAUUSD  3559.81  3589.83  3426.57  3589.76  706268.0
2026-11-26 23:00:00+00:00  BLACKBULL:XAUUSD  3589.05  3607.17  3551.41  3566.39  498883.0
2026-11-27 23:00:00+00:00  BLACKBULL:XAUUSD  3567.44  3685.29  3557.33  3653.98  534458.0
2026-11-30 23:00:00+00:00  BLACKBULL:XAUUSD  3657.34  3704.57  3608.46  3627.72  612530.0
2026-12-01 23:00:00+00:00  BLACKBULL:XAUUSD  3629.21  3677.16  3587.29  3650.95  370924.0
```

### daily index tz/attrs/cols

```text
{
  "tz": "UTC",
  "attrs": {
    "timezone": "UTC",
    "aligned_to_trading_day": true
  },
  "columns": [
    "symbol",
    "open",
    "high",
    "low",
    "close",
    "volume"
  ]
}
```

### tv.get_hist(..., timezone="Asia/Riyadh")

```text
                                     symbol     open     high      low    close    volume
datetime                                                                                 
2026-11-27 02:00:00+03:00  BLACKBULL:XAUUSD  3567.44  3685.29  3557.33  3653.98  534458.0
2026-11-30 02:00:00+03:00  BLACKBULL:XAUUSD  3657.34  3704.57  3608.46  3627.72  612530.0
2026-12-01 02:00:00+03:00  BLACKBULL:XAUUSD  3629.21  3677.16  3587.29  3650.58  370930.0
```

### tv.get_hist("CL","NYMEX", fut_contract=1, open_interest=True)

```text
                               symbol   open   high    low  close    volume  open_interest
datetime                                                                                  
2026-11-24 23:00:00+00:00  NYMEX:CL1!  80.36  82.13  79.07  82.05  209805.0       272346.0
2026-11-25 23:00:00+00:00  NYMEX:CL1!  81.68  84.27  80.13  83.68  244293.0       267791.0
2026-11-26 23:00:00+00:00  NYMEX:CL1!  84.09  86.60  82.57  83.08  254754.0       266533.0
2026-11-30 23:00:00+00:00  NYMEX:CL1!  83.45  84.85  82.28  82.40  197493.0       264957.0
2026-12-01 23:00:00+00:00  NYMEX:CL1!  82.55  84.72  82.29  84.50   68668.0       264957.0
```

### open_interest non-null count

```text
5
```

### tv.search_symbol("bank", country="SA", limit=2)

```text
[
  {
    "symbol": "1120",
    "full_name": "TADAWUL:1120",
    "description": "Al Rajhi Bank",
    "exchange": "TADAWUL",
    "exchange_id": "TADAWUL",
    "type": "stock",
    "country": "SA",
    "currency_code": "SAR",
    "typespecs": [
      "common"
    ],
    "provider_id": "ice",
    "found_by_isin": false,
    "found_by_cusip": false,
    "isin": "SA0007879113",
    "currency-logoid": "country/SA",
    "logoid": "al-rajhi-bank",
    "logo": {
      "style": "single",
      "logoid": "al-rajhi-bank"
    },
    "source_logoid": "source/TADAWUL",
    "source2": {
      "id": "TADAWUL",
      "name": "Saudi Exchange",
      "description": "Saudi Exchange"
    },
    "source_id": "TADAWUL",
    "is_primary_listing": true
  },
  {
    "symbol": "1140",
    "full_name": "TADAWUL:1140",
    "description": "Bank Albilad",
    "exchange": "TADAWUL",
    "exchange_id": "TADAWUL",
    "type": "stock",
    "country": "SA",
    "currency_code": "SAR",
    "typespecs": [
      "common"
    ],
    "provider_id": "ice",
    "found_by_isin": false,
    "found_by_cusip": false,
    "ipo_offer_time": 1118131200,
    "isin": "SA000A0D9HK3",
    "currency-logoid": "country/SA",
    "logoid": "bank-albilad",
    "logo": {
      "style": "single",
      "logoid": "bank-albilad"
    },
    "source_logoid": "source/TADAWUL",
    "source2": {
      "id": "TADAWUL",
      "name": "Saudi Exchange",
      "description": "Saudi Exchange"
    },
    "source_id": "TADAWUL",
    "is_primary_listing": true
  }
]
```

### tv.search_futures(category="metals", exchange="COMEX", limit=2)

```text
[
  {
    "symbol": "1OZ1!",
    "full_name": "COMEX:1OZ1!",
    "description": "1-Ounce Gold Futures",
    "exchange": "COMEX",
    "exchange_id": "COMEX",
    "type": "futures",
    "country": null,
    "currency_code": "USD",
    "typespecs": [
      "continuous",
      "synthetic"
    ],
    "provider_id": null,
    "product": "Commodity/Metals/Precious/Gold",
    "category": "metals",
    "categories": [
      "metals"
    ],
    "logoid": "metal/gold",
    "close": 3681.5,
    "change": 0.7870782287317774,
    "continuous": true
  },
  {
    "symbol": "AEP1!",
    "full_name": "COMEX:AEP1!",
    "description": "Aluminium European Premium Duty-Unpaid (Metal Bulletin) Futures",
    "exchange": "COMEX",
    "exchange_id": "COMEX",
    "type": "futures",
    "country": null,
    "currency_code": "USD",
    "typespecs": [
      "continuous",
      "synthetic"
    ],
    "provider_id": null,
    "product": "Commodity/Metals/NonFerrous/Aluminium",
    "category": "metals",
    "categories": [
      "metals"
    ],
    "logoid": "metal/aluminum",
    "close": 320,
    "change": -1.5384615384615385,
    "continuous": true
  }
]
```


## TvDatafeedLive / Seis / Consumer

### live.new_seis("XAUUSD","BLACKBULL",Interval.in_1_hour)

```text
Seis("XAUUSD","BLACKBULL",Interval.in_1_hour)
```

### seis.new_consumer(callback)

```text
Consumer(Seis("XAUUSD","BLACKBULL",Interval.in_1_hour),<lambda>)
```

### seis.get_consumers()

```text
[
  "Consumer(Seis(\"XAUUSD\",\"BLACKBULL\",Interval.in_1_hour),<lambda>)"
]
```

### seis.get_hist(n_bars=3)

```text
                                     symbol     open     high      low    close   volume
datetime                                                                                
2026-12-01 11:00:00+00:00  BLACKBULL:XAUUSD  3653.10  3670.15  3651.76  3659.27  21107.0
2026-12-01 12:00:00+00:00  BLACKBULL:XAUUSD  3659.28  3677.16  3655.05  3663.18  23914.0
2026-12-01 13:00:00+00:00  BLACKBULL:XAUUSD  3662.98  3669.38  3649.34  3650.79  18838.0
```

### live.get_hist(..., timezone="UTC", n_bars=2)

```text
                                     symbol     open     high      low    close   volume
datetime                                                                                
2026-12-01 12:00:00+00:00  BLACKBULL:XAUUSD  3659.28  3677.16  3655.05  3663.18  23914.0
2026-12-01 13:00:00+00:00  BLACKBULL:XAUUSD  3662.98  3669.38  3649.34  3650.73  18846.0
```

### cleanup

```text
{
  "del_consumer": true,
  "del_seis": true,
  "del_tvdatafeed": "ok"
}
```


## Interval

### Interval members

```text
{
  "in_1_minute": "1",
  "in_3_minute": "3",
  "in_5_minute": "5",
  "in_15_minute": "15",
  "in_30_minute": "30",
  "in_45_minute": "45",
  "in_1_hour": "1H",
  "in_2_hour": "2H",
  "in_3_hour": "3H",
  "in_4_hour": "4H",
  "in_daily": "1D",
  "in_weekly": "1W",
  "in_monthly": "1M"
}
```
