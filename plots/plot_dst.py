# -*- coding: utf-8 -*-
"""
Created on Mon Oct  5 18:51:03 2026

@author: Luiz
"""

def plot_single_dst():
    import datetime as dt 
    
    df = c.low_omni()
    start  = dt.datetime(2024, 5, 7)
    end = dt.datetime(2024, 5, 24)
    ds = df.loc[
           (df.index > start) &
           (df.index < end)]
    
    
    fig, ax = plt.subplots(
        dpi = 300, 
        figsize = (12, 6))
    
    ax.plot(ds['dst'], lw = 2)
    ax.axhline(0, linestyle = ':')
    b.format_days_axes(ax, freq = 2, second_axes = True)
    ax.set(xlabel = 'Dias', ylabel = 'Dst (nT)')