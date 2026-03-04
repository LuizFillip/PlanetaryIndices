# from __future__ import division
# from __future__ import print_function
# from future import standard_library
# standard_library.install_aliases()
# from builtins import str
# from builtins import range
# from datetime import datetime, timedelta, date
# from pickle import load, dump
# import numpy as np
# import os
# from numpy import nanmean
# import sys
# import glob
# import pandas as pd


# END_YEAR = date.today().year + 1
# EPOCH = datetime(1932, 1, 1)
# PYGLOW_PATH = os.path.dirname(__file__)
# if not PYGLOW_PATH:  # Corner case: we are in the installation directory
#     PYGLOW_PATH = './'

# # File to store table of index file modification times:
# MTIME_TABLE_FNAME = os.path.join(PYGLOW_PATH, 'mtime_table.pkl')

# # File to store cached geophysical_indices array:
# GEOPHYSICAL_INDICES_FNAME = os.path.join(
#     PYGLOW_PATH,
#     'geophysical_indices.npy',
# )

# def get_mtime_table():
#     """

#     """
#     mtime_table = {}

#     # kpap files:
#     for y in range(1932, END_YEAR):
#         fn = PYGLOW_PATH + "/kpap/%4i" % y
#         if os.path.isfile(fn):
#             mtime_table[fn] = os.path.getmtime(fn)

#     # dst files:
#     oldies = ['1957_1969', '1970_1989', '1990_2004']
#     dst_path = '%s/dst/' % PYGLOW_PATH
#     files = glob.glob('%s??????' % dst_path)  # files like 201407
#     old_files = [
#         '%s%s' % (dst_path, old) for old in oldies
#     ]  # older files listed above
#     files.extend(old_files)  # a list of every dst file
#     for fn in files:
#         mtime_table[fn] = os.path.getmtime(fn)

#     # ae files:
#     ae_path = '%s/ae/' % PYGLOW_PATH
#     files = glob.glob('%s*' % ae_path)  # find files like 1975
#     for fn in files:
#         mtime_table[fn] = os.path.getmtime(fn)

#     return mtime_table


# def update_required():
#     """
#     Determines if new data are available to index into geophysical_indices.npy
#     """
#     if not os.path.isfile(MTIME_TABLE_FNAME):
#         return True
#     else:
#         with open(MTIME_TABLE_FNAME, 'rb') as fid:
#             mtime_table = load(fid)
#         new_mtime_table = get_mtime_table()
#         for key, val in new_mtime_table.items():
#             try:
#                 if mtime_table[key] != new_mtime_table[key]:
#                     return True
#             except (IndexError, KeyError):
#                 # Differing keys in mtime_tables,
#                 # so we need to update:
#                 return True
#         # All current file modification times matched those associated
#         # with cached geophysical_indices
#         return False


# def generate_kpap():


#     print('[generate_kpap.py] Generating geophysical indices table...')
    
#     # Files have changed --- update geophysical indices"""
#     mtime_table = get_mtime_table()
    
#     """ Part 1: Parsing the raw data files """
#     # Create empty dictionaries:
#     ap = {}
#     kp = {}
#     f107 = {}
#     daily_kp = {}
#     daily_ap = {}
#     f107a = {}
#     dst = {}
#     ae = {}
    
#     kpap = pd.read_csv(PYGLOW_PATH +'/kpap/Kp_ap_Ap_SN_F107_since_1932.txt',
#                        delim_whitespace=True, comment='#', header=None)
#     for i in range(len(kpap)):
#         vals = kpap.loc[i]
#         year = int(vals[0])
#         month = int(vals[1])
#         day = int(vals[2])
#         kp[datetime(year, month, day, 0)] = vals[7]
#         kp[datetime(year, month, day, 3)] = vals[8]
#         kp[datetime(year, month, day, 6)] = vals[9]
#         kp[datetime(year, month, day, 9)] = vals[10]
#         kp[datetime(year, month, day, 12)] = vals[11]
#         kp[datetime(year, month, day, 15)] = vals[12]
#         kp[datetime(year, month, day, 18)] = vals[13]
#         kp[datetime(year, month, day, 21)] = vals[14]
    
#         ap[datetime(year, month, day, 0)] = vals[15]
#         ap[datetime(year, month, day, 3)] = vals[16]
#         ap[datetime(year, month, day, 6)] = vals[17]
#         ap[datetime(year, month, day, 9)] = vals[18]
#         ap[datetime(year, month, day, 12)] = vals[19]
#         ap[datetime(year, month, day, 15)] = vals[20]
#         ap[datetime(year, month, day, 18)] = vals[21]
#         ap[datetime(year, month, day, 21)] = vals[22]
    
#         daily_kp[datetime(year, month, day)] = np.sum(vals[7:15])
#         daily_ap[datetime(year, month, day)] = np.mean(vals[15:23])
    
#         try:
#             temp = float(vals[26])  # f107
#         except ValueError:
#             temp = float('NaN')  # If the string is empty, just use NaN
    
#         if temp == 0.:  # Replace 0's of f107 with NaN
#             temp = float('NaN')
    
#         if temp == -1:  # Replace -1's of f107 with NaN
#             temp = float('NaN')
    
#         f107[datetime(year, month, day)] = temp
#     del kpap
    
#     # Caculate f107a:
#     for dn, value in f107.items():
#         f107_81values = []
#         for dday in range(-40, 41):  # 81 day sliding window
#             dt = timedelta(dday)
#             try:
#                 f107_81values.append(f107[dn+dt])
#             except KeyError:
#                 f107_81values.append(float('NaN'))
#         f107a[dn] = np.nan if all(np.isnan(f107_81values)) else \
#             np.nanmean(f107_81values)
    
#     # Read in DST values.
#     # (1) Read old files that were shipped with pyglow.
#     # (2) Search the dst/ folder for all new files, and read them.
#     oldies = ['1957_1969', '1970_1989', '1990_2004']
#     dst_path = '%s/dst/' % PYGLOW_PATH
#     files = glob.glob('%s??????' % dst_path)  # files like 201407
#     # Older files listed above:
#     old_files = ['%s%s' % (dst_path, old) for old in oldies]
#     files.extend(old_files)  # a list of every dst file
#     for fn in files:
#         with open(fn, 'r') as f:
#             s = f.readlines()
#         for x in s:
#             if len(x) <= 1:
#                 break  # reached last line. Done with this file.
#             yr23 = x[3:5]  # 3rd and 4th digits of year
#             month = int(x[5:7])
#             day = int(x[8:10])
#             yr12 = x[14:16]  # 1st and 2nd digits of year
#             base = int(x[16:20])  # "Base value, unit 100 nT"
#             year = int('%02s%02s' % (yr12, yr23))
#             dst_per_hour = np.zeros(24)
#             for i in range(24):
#                 dsthr = base*100 + int(x[20+4*i:24+4*i])
#                 if dsthr == 9999:
#                     dsthr = np.nan
#                 dst_per_hour[i] = dsthr
#             dst[datetime(year, month, day)] = dst_per_hour
    
#     # Read in AE values.
#     ae_path = '%s/ae/' % PYGLOW_PATH
#     files = glob.glob('%s*' % ae_path)  # find files like 1975
#     for fn in files:
#         with open(fn, 'r') as f:
#             s = f.readlines()
#         for x in s:
#             if len(x) <= 1:
#                 break  # reached last line. Done with this file.
#             yr23 = int(x[0:2])  # 3rd and 4th digits of year
#             month = int(x[2:4])
#             day = int(x[4:6])
#             year = int(fn.split("/")[-1][:4])
#             # in case file contains an extra day:
#             if yr23 != int(str(year)[2:4]):
#                 break
#             hour = int(x[6:8])
#             if hour == 0:
#                 ae_per_hour = np.zeros(24)
#             aehr = int(x[8:14])
#             if aehr == 99999:
#                 aehr = np.nan
#             ae_per_hour[hour] = aehr
#             ae[datetime(year, month, day)] = ae_per_hour
    
#     """ Part 2: placing indices in 'geophysical_indices' array """
#     # time to put the values into a numpy array, geophysical_indices
#     end_day = datetime.today()
#     total_days = (end_day-EPOCH).days+1
#     geophysical_indices = np.zeros((68, total_days))*float('nan')
    
#     i = 0
#     while i < total_days:  # Try every day. Some will be NaN.
#         dn = EPOCH + timedelta(i)  # Increment a day
    
#         try:  # This will fail if kp/ap data doesn't exist on this day:
#             geophysical_indices[0, i] = \
#                 kp[datetime(dn.year, dn.month, dn.day, 0)]
#             geophysical_indices[1, i] = \
#                 kp[datetime(dn.year, dn.month, dn.day, 3)]
#             geophysical_indices[2, i] = \
#                 kp[datetime(dn.year, dn.month, dn.day, 6)]
#             geophysical_indices[3, i] = \
#                 kp[datetime(dn.year, dn.month, dn.day, 9)]
#             geophysical_indices[4, i] = \
#                 kp[datetime(dn.year, dn.month, dn.day, 12)]
#             geophysical_indices[5, i] = \
#                 kp[datetime(dn.year, dn.month, dn.day, 15)]
#             geophysical_indices[6, i] = \
#                 kp[datetime(dn.year, dn.month, dn.day, 18)]
#             geophysical_indices[7, i] = \
#                 kp[datetime(dn.year, dn.month, dn.day, 21)]
    
#             geophysical_indices[8, i] = \
#                 ap[datetime(dn.year, dn.month, dn.day, 0)]
#             geophysical_indices[9, i] = \
#                 ap[datetime(dn.year, dn.month, dn.day, 3)]
#             geophysical_indices[10, i] = \
#                 ap[datetime(dn.year, dn.month, dn.day, 6)]
#             geophysical_indices[11, i] = \
#                 ap[datetime(dn.year, dn.month, dn.day, 9)]
#             geophysical_indices[12, i] = \
#                 ap[datetime(dn.year, dn.month, dn.day, 12)]
#             geophysical_indices[13, i] = \
#                 ap[datetime(dn.year, dn.month, dn.day, 15)]
#             geophysical_indices[14, i] = \
#                 ap[datetime(dn.year, dn.month, dn.day, 18)]
#             geophysical_indices[15, i] = \
#                 ap[datetime(dn.year, dn.month, dn.day, 21)]
    
#             geophysical_indices[18, i] = \
#                 daily_kp[datetime(dn.year, dn.month, dn.day)]
#             geophysical_indices[19, i] = \
#                 daily_ap[datetime(dn.year, dn.month, dn.day)]
    
#         except KeyError:
#             pass
    
#         try:  # This will fail if no f10.7 data are available on this day
#             geophysical_indices[16, i] = \
#                 f107[datetime(dn.year, dn.month, dn.day)]
#             geophysical_indices[17, i] = \
#                 f107a[datetime(dn.year, dn.month, dn.day)]
#         except KeyError:
#             pass
    
#         try:  # This will fail if no dst data are available on this day
#             geophysical_indices[20:44, i] = dst[dn]
#         except KeyError:
#             pass
    
#         try:  # This will fail if no ae data are available on this day
#             geophysical_indices[44:68, i] = ae[dn]
#         except KeyError:
#             pass
    
#         i = i + 1
    
#     # Update file cache:
#     with open(MTIME_TABLE_FNAME, 'wb') as fid:
#         dump(mtime_table, fid, -1)
#     np.save(GEOPHYSICAL_INDICES_FNAME, geophysical_indices)
#     print("[generate_kpap.py] Generated: {}".format(GEOPHYSICAL_INDICES_FNAME))
    
#     # update = update_required()
    
#     # print(update)
    
#     # if update:
#     #     # Fetch indices (it will also save a file):
#     #     geophysical_indices = generate_kpap()
#     # else:
#     #     # Update not required, load cached indices:
#     #     geophysical_indices = np.load(GEOPHYSICAL_INDICES_FNAME)
    
    
    
#     # def fetch():
#     #     """
#     #     Main interface to retrieve geophysical indices
    
#     #     :return geophysical_indices: data structure containing geophysical indices
    
#     #     """
    
#     #     # Do we need to update / generate a file?
        
    
#     #     return geophysical_indices
#     # generate_kpap()
    
#     # Files have changed --- update geophysical indices"""
    
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from datetime import datetime,  date
from pickle import load, dump
import glob

import numpy as np
import pandas as pd


# -----------------------------
# Config
# -----------------------------
EPOCH = datetime(1932, 1, 1)
END_YEAR = date.today().year + 1

PYGLOW_PATH = Path(__file__).resolve().parent
MTIME_TABLE_FNAME = PYGLOW_PATH / "mtime_table.pkl"
GEOPHYSICAL_INDICES_FNAME = PYGLOW_PATH / "geophysical_indices.npy"


# -----------------------------
# Helpers: file mtimes
# -----------------------------
def get_mtime_table(base: Path = PYGLOW_PATH) -> dict[str, float]:
    mtime_table: dict[str, float] = {}

    # kpap files: /kpap/YYYY
    kpap_dir = base / "kpap"
    for y in range(1932, END_YEAR):
        fn = kpap_dir / f"{y:4d}"
        if fn.is_file():
            mtime_table[str(fn)] = fn.stat().st_mtime

    # dst files: /dst/?????? and oldies
    dst_dir = base / "dst"
    oldies = ["1957_1969", "1970_1989", "1990_2004"]
    files = glob.glob(str(dst_dir / "??????"))
    files.extend([str(dst_dir / old) for old in oldies])
    for fn in files:
        p = Path(fn)
        if p.is_file():
            mtime_table[str(p)] = p.stat().st_mtime

    # ae files: /ae/*
    ae_dir = base / "ae"
    for fn in glob.glob(str(ae_dir / "*")):
        p = Path(fn)
        if p.is_file():
            mtime_table[str(p)] = p.stat().st_mtime

    return mtime_table


def update_required() -> bool:
    """True se índices precisam ser regenerados."""
    if not MTIME_TABLE_FNAME.is_file() or not GEOPHYSICAL_INDICES_FNAME.is_file():
        return True

    with MTIME_TABLE_FNAME.open("rb") as f:
        old = load(f)

    new = get_mtime_table()
    if old.keys() != new.keys():
        return True

    # qualquer mudança de mtime => update
    for k, v in new.items():
        if old.get(k) != v:
            return True

    return False


# -----------------------------
# Parsing: KP/AP/F10.7
# -----------------------------
def parse_kpap_table(base: Path = PYGLOW_PATH) -> pd.DataFrame:
    """
    Lê Kp/Ap/F10.7 desde 1932 a partir do arquivo txt.
    Retorna DataFrame diário com colunas:
      - kp_0..kp_21 (8 valores)
      - ap_0..ap_21 (8 valores)
      - daily_kp, daily_ap
      - f107
    """
    fn = base / "kpap" / "Kp_ap_Ap_SN_F107_since_1932.txt"
    kpap = pd.read_csv(fn, delim_whitespace=True, comment="#", header=None)

    # data
    dt_index = pd.to_datetime(
        dict(year=kpap[0].astype(int), month=kpap[1].astype(int), day=kpap[2].astype(int))
    )
    kpap.index = dt_index

    kp_cols = [f"kp_{h}" for h in (0, 3, 6, 9, 12, 15, 18, 21)]
    ap_cols = [f"ap_{h}" for h in (0, 3, 6, 9, 12, 15, 18, 21)]

    kp = kpap.loc[:, 7:14].copy()
    kp.columns = kp_cols

    ap = kpap.loc[:, 15:22].copy()
    ap.columns = ap_cols

    daily_kp = kp.sum(axis=1).rename("daily_kp")
    daily_ap = ap.mean(axis=1).rename("daily_ap")

    # f107 em col 26 (pode ter vazio)
    f107 = pd.to_numeric(kpap[26], errors="coerce")
    f107 = f107.replace({0.0: np.nan, -1.0: np.nan}).rename("f107")

    out = pd.concat([kp, ap, daily_kp, daily_ap, f107], axis=1)
    out.index.name = "date"
    return out.sort_index()


def compute_f107a(f107_daily: pd.Series) -> pd.Series:
    """
    F10.7A = média móvel de 81 dias (±40) centrada.
    """
    # garante frequência diária contínua para rolling temporal por ponto
    s = f107_daily.asfreq("D")
    f107a = s.rolling(window=81, center=True, min_periods=1).mean()
    return f107a.rename("f107a")


# -----------------------------
# Parsing: DST/AE
# -----------------------------
def parse_dst_files(base: Path = PYGLOW_PATH) -> pd.DataFrame:
    """
    Retorna DataFrame diário com 24 colunas dst_00..dst_23 (nT).
    Index: datetime (00:00 do dia).
    """
    dst_dir = base / "dst"
    oldies = ["1957_1969", "1970_1989", "1990_2004"]
    files = glob.glob(str(dst_dir / "??????"))
    files.extend([str(dst_dir / old) for old in oldies])

    rows = []
    idx = []

    for fn in files:
        p = Path(fn)
        if not p.is_file():
            continue
        with p.open("r") as f:
            for line in f:
                if len(line) <= 1:
                    break
                yr23 = line[3:5]
                month = int(line[5:7])
                day = int(line[8:10])
                yr12 = line[14:16]
                base_val = int(line[16:20])  # unit 100 nT
                year = int(f"{yr12}{yr23}")

                vals = np.empty(24, dtype=float)
                for i in range(24):
                    v = base_val * 100 + int(line[20 + 4 * i : 24 + 4 * i])
                    vals[i] = np.nan if v == 9999 else v

                idx.append(datetime(year, month, day))
                rows.append(vals)

    if not rows:
        cols = [f"dst_{h:02d}" for h in range(24)]
        return pd.DataFrame(columns=cols, index=pd.DatetimeIndex([], name="date"))

    cols = [f"dst_{h:02d}" for h in range(24)]
    df = pd.DataFrame(rows, index=pd.DatetimeIndex(idx, name="date"), columns=cols)
    return df.sort_index()


def parse_ae_files(base: Path = PYGLOW_PATH) -> pd.DataFrame:
    """
    Retorna DataFrame diário com 24 colunas ae_00..ae_23 (nT).
    Index: datetime (00:00 do dia).
    """
    ae_dir = base / "ae"
    files = glob.glob(str(ae_dir / "*"))

    out: dict[datetime, np.ndarray] = {}

    for fn in files:
        p = Path(fn)
        if not p.is_file():
            continue

        year = int(p.name[:4])

        with p.open("r") as f:
            for line in f:
                if len(line) <= 1:
                    break

                yr23 = int(line[0:2])
                month = int(line[2:4])
                day = int(line[4:6])

                # proteção: arquivo pode ter um “dia extra”
                if yr23 != int(str(year)[2:4]):
                    break

                hour = int(line[6:8])
                aehr = int(line[8:14])
                val = np.nan if aehr == 99999 else aehr

                key = datetime(year, month, day)
                if key not in out:
                    out[key] = np.full(24, np.nan, dtype=float)
                out[key][hour] = val

    if not out:
        cols = [f"ae_{h:02d}" for h in range(24)]
        return pd.DataFrame(columns=cols, index=pd.DatetimeIndex([], name="date"))

    idx = sorted(out.keys())
    rows = [out[k] for k in idx]
    cols = [f"ae_{h:02d}" for h in range(24)]
    df = pd.DataFrame(rows, index=pd.DatetimeIndex(idx, name="date"), columns=cols)
    return df.sort_index()


# -----------------------------
# Build array (68 x total_days)
# -----------------------------
def build_geophysical_indices(
    kpap_daily: pd.DataFrame,
    dst_daily: pd.DataFrame,
    ae_daily: pd.DataFrame,
) -> np.ndarray:
    """
    Monta array (68, total_days) desde EPOCH até hoje.
    Layout compatível com seu código original:
      0-7   : kp 0..21
      8-15  : ap 0..21
      16    : f107
      17    : f107a
      18    : daily_kp
      19    : daily_ap
      20-43 : dst 24h
      44-67 : ae 24h
    """
    end_day = datetime.today()
    dates = pd.date_range(start=EPOCH.date(), end=end_day.date(), freq="D")
    n = len(dates)

    # reindex para garantir alinhamento
    kpap = kpap_daily.reindex(dates)
    dst = dst_daily.reindex(dates)
    ae = ae_daily.reindex(dates)

    # f107a
    f107a = compute_f107a(kpap["f107"]).reindex(dates)

    arr = np.full((68, n), np.nan, dtype=float)

    # KP/AP 8x
    kp_cols = [f"kp_{h}" for h in (0, 3, 6, 9, 12, 15, 18, 21)]
    ap_cols = [f"ap_{h}" for h in (0, 3, 6, 9, 12, 15, 18, 21)]
    arr[0:8, :] = kpap[kp_cols].to_numpy().T
    arr[8:16, :] = kpap[ap_cols].to_numpy().T

    # f107 / f107a / daily kp/ap
    arr[16, :] = kpap["f107"].to_numpy()
    arr[17, :] = f107a.to_numpy()
    arr[18, :] = kpap["daily_kp"].to_numpy()
    arr[19, :] = kpap["daily_ap"].to_numpy()

    # dst / ae
    dst_cols = [f"dst_{h:02d}" for h in range(24)]
    ae_cols = [f"ae_{h:02d}" for h in range(24)]
    if not dst.empty:
        arr[20:44, :] = dst[dst_cols].to_numpy().T
    if not ae.empty:
        arr[44:68, :] = ae[ae_cols].to_numpy().T

    return arr


# -----------------------------
# Main: generate
# -----------------------------
def generate_kpap() -> np.ndarray:
    print("[generate_kpap] Generating geophysical indices table...")

    mtime_table = get_mtime_table()

    # Parse
    kpap_daily = parse_kpap_table()
    dst_daily = parse_dst_files()
    ae_daily = parse_ae_files()

    geophysical_indices = build_geophysical_indices(kpap_daily, dst_daily, ae_daily)

    # Cache
    with MTIME_TABLE_FNAME.open("wb") as f:
        dump(mtime_table, f, protocol=-1)
    np.save(GEOPHYSICAL_INDICES_FNAME, geophysical_indices)

    print(f"[generate_kpap] Generated: {GEOPHYSICAL_INDICES_FNAME}")
    return geophysical_indices


def fetch() -> np.ndarray:
    """
    Interface: retorna geophysical_indices (carrega cache se estiver válido).
    """
    if update_required():
        return generate_kpap()
    return np.load(GEOPHYSICAL_INDICES_FNAME)

fetch()