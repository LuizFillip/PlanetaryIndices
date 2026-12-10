import datetime as dt 
import core as c 
import matplotlib.pyplot as plt 
import base as b 

def plot_single_dst(start, end):
    
    
    df = c.low_omni()
    
    ds = df.loc[
           (df.index > start) &
           (df.index < end)
           ]
    
    
    fig, ax = plt.subplots(
        dpi = 300, 
        figsize = (12, 6)
        )
    
    ax.plot(ds['dst'], lw = 2)
    ax.axhline(0, linestyle = ':')
    b.format_days_axes(ax, freq = 10, second_axes = True)
    ax.set(
        xlabel = 'Days',
        ylabel = 'Dst (nT)'
        )
    
    ax.axhline(-30, color = 'red')
    
start  = dt.datetime(2025, 1, 15)
end = dt.datetime(2025, 4, 1)

plot_single_dst(start, end)