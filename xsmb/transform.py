import pandas as pd
import logging
from xsmb.config import region_name

def to_dataFrame(result2: list[dict], region_name: str = region_name) -> pd.DataFrame:
    start_date = pd.Timestamp.now(tz='UTC') - pd.Timedelta(days=7)
    end_date = pd.Timestamp.now(tz='UTC')
    res_list_2 = []
    for page in result2:
        for i in page["data"]:
            if i["province"]["name"] == region_name and (start_date <= pd.to_datetime(i["date"]) <= end_date):
                dict_7_day = {}
                dict_7_day["date"] = i["date"]
                dict_7_day["KQ GDB"] = i["results"][0]["values"]
                dict_7_day["KQ G1"] = i["results"][1]["values"]
                dict_7_day["KQ G2"] = i["results"][2]["values"]          
                res_list_2.append(dict_7_day)
    return pd.DataFrame(res_list_2)

def export_csv(df: pd.DataFrame, path: str) -> None:
    df.to_csv(path, index = False, encoding = "utf-8-sig")

   