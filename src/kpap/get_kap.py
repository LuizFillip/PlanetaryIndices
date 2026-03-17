# from __future__ import division
# from __future__ import print_function
# from __future__ import absolute_import
# from datetime import datetime
# import numpy as np

# from geophysical_indices import generate_kpap

# # Fetch geophysical indices (Global variable to make it fast):
# GEOPHYSICAL_INDICES = generate_kpap #.fetch()

# def cubic_interp1d(x0, x, y):
#     """
#     Interpolate a 1-D function using cubic splines.
#       x0 : a float or an 1d-array
#       x : (N,) array_like
#           A 1-D array of real/complex values.
#       y : (N,) array_like
#           A 1-D array of real values. The length of y along the
#           interpolation axis must be equal to the length of x.

#     Implement a trick to generate at first step the cholesky matrice L of
#     the tridiagonal matrice A (thus L is a bidiagonal matrice that
#     can be solved in two distinct loops).

#     additional ref: www.math.uh.edu/~jingqiu/math4364/spline.pdf
#     """
#     x = np.asfarray(x)
#     y = np.asfarray(y)

#     # remove non finite values
#     # indexes = np.isfinite(x)
#     # x = x[indexes]
#     # y = y[indexes]

#     # check if sorted
#     if np.any(np.diff(x) < 0):
#         indexes = np.argsort(x)
#         x = x[indexes]
#         y = y[indexes]

#     size = len(x)

#     xdiff = np.diff(x)
#     ydiff = np.diff(y)

#     # allocate buffer matrices
#     Li = np.empty(size)
#     Li_1 = np.empty(size-1)
#     z = np.empty(size)

#     # fill diagonals Li and Li-1 and solve [L][y] = [B]
#     Li[0] = (2*xdiff[0])**.5
#     Li_1[0] = 0.0
#     B0 = 0.0 # natural boundary
#     z[0] = B0 / Li[0]

#     for i in range(1, size-1, 1):
#         Li_1[i] = xdiff[i-1] / Li[i-1]
#         Li[i] = (2*(xdiff[i-1]+xdiff[i]) - Li_1[i-1] * Li_1[i-1])**.5
#         Bi = 6*(ydiff[i]/xdiff[i] - ydiff[i-1]/xdiff[i-1])
#         z[i] = (Bi - Li_1[i-1]*z[i-1])/Li[i]

#     i = size - 1
#     Li_1[i-1] = xdiff[-1] / Li[i-1]
#     Li[i] = (2*xdiff[-1] - Li_1[i-1] * Li_1[i-1])**.5
#     Bi = 0.0 # natural boundary
#     z[i] = (Bi - Li_1[i-1]*z[i-1])/Li[i]

#     # solve [L.T][x] = [y]
#     i = size-1
#     z[i] = z[i] / Li[i]
#     for i in range(size-2, -1, -1):
#         z[i] = (z[i] - Li_1[i-1]*z[i+1])/Li[i]

#     # find index
#     index = x.searchsorted(x0)

#     np.clip(index, 1, size-1, index)

#     xi1, xi0 = x[index], x[index-1]
#     yi1, yi0 = y[index], y[index-1]
#     zi1, zi0 = z[index], z[index-1]
#     hi1 = xi1 - xi0

#     # calculate cubic
#     f0 = zi0/(6*hi1)*(xi1-x0)**3 + \
#          zi1/(6*hi1)*(x0-xi0)**3 + \
#          (yi1/hi1 - zi1*hi1/6)*(x0-xi0) + \
#          (yi0/hi1 - zi0*hi1/6)*(xi1-x0)
#     return f0

# def get_kpap(dn):
#     """
#     Function: get_kpap(dn)
#     ---------------------
#     returns the geophysical indices for datetime object dn

#     Inputs:
#     --------
#         dn : datetime object of the requested time

#     Outputs:
#     --------
#         kp, ap, f107, f107a, f107p, daily_kp, daily_ap, dst, ae, ap1

#         ap1 == the interpolated ap index to avoid DWM discontinuities

#     History:
#     --------
#         7/21/12 Created, Timothy Duly (duly2@illinois.edu)

#     """
#     EPOCH = datetime(1932, 1, 1)

#     dn_floor = datetime(dn.year, dn.month, dn.day)
#     day_index = (dn_floor - EPOCH).days
#     hour_index = int(np.floor(dn.hour/3.))


#     kp = GEOPHYSICAL_INDICES[hour_index, day_index]
#     ap = GEOPHYSICAL_INDICES[hour_index+8, day_index]

#     apall = GEOPHYSICAL_INDICES[:, day_index - 1][8:16]
#     apall = np.append(apall,GEOPHYSICAL_INDICES[:, day_index][8:16])
#     apall = np.append(apall,GEOPHYSICAL_INDICES[:, day_index + 1][8:16])

#     aphours = np.array([1.5, 4.5, 7.5, 10.5, 13.5, 16.5, 19.5, 22.5])
#     aphours = np.arange(-22.5,48,3)
#     mestime = dn.hour+dn.minute/60.+dn.second/3600.
#     aphoursn= np.sort(np.append(np.linspace(np.min(aphours),np.max(aphours),10000),mestime))

#     aphours = aphours[~np.isnan(apall)]
#     apall = apall[~np.isnan(apall)]


#     ap1 = cubic_interp1d([mestime,mestime], aphours, apall)[0]

#     f107 = GEOPHYSICAL_INDICES[16, day_index]
#     f107a = GEOPHYSICAL_INDICES[17, day_index]
#     f107p = GEOPHYSICAL_INDICES[16, day_index-1]

#     daily_kp = GEOPHYSICAL_INDICES[18, day_index]
#     daily_ap = GEOPHYSICAL_INDICES[19, day_index]

#     dst = GEOPHYSICAL_INDICES[20+dn.hour, day_index]
#     ae = GEOPHYSICAL_INDICES[44+dn.hour, day_index]

#     return kp, ap, f107, f107a, f107p, daily_kp, daily_ap, dst, ae, ap1

from __future__ import annotations

from datetime import datetime
from functools import lru_cache
import numpy as np

# Ideal: geophysical_indices.py expõe fetch() que usa cache em disco (mtime + npy)
# Se você só tem generate_kpap(), use ela, mas fetch() é melhor.
from indices import fetch  # <- recomendado


EPOCH = datetime(1932, 1, 1)


@lru_cache(maxsize=1)
def _get_indices() -> np.ndarray:
    """
    Carrega geophysical_indices (68 x Ndays) só uma vez por execução.
    """
    gi = fetch()  # carrega do .npy se não precisar atualizar; senão gera
    if not isinstance(gi, np.ndarray) or gi.ndim != 2 or gi.shape[0] != 68:
        raise ValueError(f"GEOPHYSICAL_INDICES inválido. Esperado shape (68, N). Recebi {getattr(gi,'shape',None)}")
    return gi


def cubic_interp1d(x0, x, y):
    """
    Interpolação cúbica 1D (spline natural) para x0 escalar ou array.

    Nota: exige x crescente e pontos suficientes.
    """
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)

    # remove NaNs/Infs (mais robusto)
    ok = np.isfinite(x) & np.isfinite(y)
    x = x[ok]
    y = y[ok]

    if x.size < 2:
        return np.full_like(np.asarray(x0, dtype=float), np.nan, dtype=float)

    # garante ordenação
    if np.any(np.diff(x) < 0):
        idx = np.argsort(x)
        x = x[idx]
        y = y[idx]

    n = x.size
    if n == 2:
        # fallback linear (spline cúbica precisa de mais pontos pra ficar estável)
        return np.interp(x0, x, y)

    xdiff = np.diff(x)
    ydiff = np.diff(y)

    Li = np.empty(n, dtype=float)
    Li_1 = np.empty(n - 1, dtype=float)
    z = np.empty(n, dtype=float)

    # natural boundary
    Li[0] = np.sqrt(2 * xdiff[0])
    Li_1[0] = 0.0
    z[0] = 0.0 / Li[0]

    for i in range(1, n - 1):
        Li_1[i] = xdiff[i - 1] / Li[i - 1]
        Li[i] = np.sqrt(2 * (xdiff[i - 1] + xdiff[i]) - Li_1[i - 1] ** 2)
        Bi = 6 * (ydiff[i] / xdiff[i] - ydiff[i - 1] / xdiff[i - 1])
        z[i] = (Bi - Li_1[i - 1] * z[i - 1]) / Li[i]

    i = n - 1
    Li_1[i - 1] = xdiff[-1] / Li[i - 1]
    Li[i] = np.sqrt(2 * xdiff[-1] - Li_1[i - 1] ** 2)
    z[i] = (0.0 - Li_1[i - 1] * z[i - 1]) / Li[i]

    # back substitution
    z[i] = z[i] / Li[i]
    for i in range(n - 2, -1, -1):
        z[i] = (z[i] - (Li_1[i - 1] if i - 1 >= 0 else 0.0) * z[i + 1]) / Li[i]

    x0a = np.asarray(x0, dtype=float)
    idx = np.searchsorted(x, x0a)
    idx = np.clip(idx, 1, n - 1)

    xi1, xi0 = x[idx], x[idx - 1]
    yi1, yi0 = y[idx], y[idx - 1]
    zi1, zi0 = z[idx], z[idx - 1]
    h = xi1 - xi0

    f0 = (
        zi0 / (6 * h) * (xi1 - x0a) ** 3
        + zi1 / (6 * h) * (x0a - xi0) ** 3
        + (yi1 / h - zi1 * h / 6) * (x0a - xi0)
        + (yi0 / h - zi0 * h / 6) * (xi1 - x0a)
    )
    return f0


def get_kpap(dn: datetime):
    """
    Retorna (kp, ap, f107, f107a, f107p, daily_kp, daily_ap, dst, ae, ap1)
    para um datetime dn.

    ap1 = ap interpolado (cúbico) para suavizar descontinuidades de 3h.
    """
    gi = _get_indices()

    dn_floor = datetime(dn.year, dn.month, dn.day)
    day_index = (dn_floor - EPOCH).days
    if day_index < 1 or day_index >= gi.shape[1] - 1:
        raise IndexError(
            f"dn fora do intervalo suportado. day_index={day_index}, Ndays={gi.shape[1]}"
        )

    hour_index = int(dn.hour // 3)

    kp = gi[hour_index, day_index]
    ap = gi[hour_index + 8, day_index]

    # ap do dia anterior, atual e próximo (8+8+8 = 24 valores, 3 em 3 horas)
    apall = np.concatenate([
        gi[8:16, day_index - 1],
        gi[8:16, day_index],
        gi[8:16, day_index + 1],
    ])

    # horas centradas dos bins de 3h: [-22.5 ... 46.5]
    aphours = np.arange(-22.5, 48.0, 3.0)

    # tempo dentro do dia em horas (0-24)
    mestime = dn.hour + dn.minute / 60.0 + dn.second / 3600.0

    # remove NaNs antes de interpolar
    ok = np.isfinite(apall)
    ap1 = cubic_interp1d(mestime, aphours[ok], apall[ok])

    # escalares
    ap1 = float(np.asarray(ap1).reshape(-1)[0])

    f107 = gi[16, day_index]
    f107a = gi[17, day_index]
    f107p = gi[16, day_index - 1]

    daily_kp = gi[18, day_index]
    daily_ap = gi[19, day_index]

    dst = gi[20 + dn.hour, day_index]
    ae = gi[44 + dn.hour, day_index]

    return kp, ap, f107, f107a, f107p, daily_kp, daily_ap, dst, ae, ap1

def test_dn():
    import datetime as dt 
    
    dn = dt.datetime(2019,2,1)
    get_kpap(dn)
    
import core as c 



