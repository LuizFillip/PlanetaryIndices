import base as b 
import matplotlib.pyplot as plt
import datetime as dt 
import indices as pl 

    
def plot_high_resolution(
        ds,   
        translate = False
       ):
    
    fig, ax = plt.subplots(
        dpi = 300,
        figsize = (14, 12), 
        nrows = 4, 
        sharex = True
        )
     
    plt.subplots_adjust(hspace = 0.05)
    
    pl.plot_solar_speed(
        ax[0], ds,
        vmax = 900, 
        step = 300
        )
    
    pl.plot_SymH(
        ax[1], 
        ds,
        ylim = [-70, 30],
        step = 30
        )
    
    pl.plot_magnetic_fields(
        ax[2], 
        ds, 
        ylim = 10, 
        step = 5, 
        by = False
        )
    
    pl.plot_auroral(
        ax[3], 
        ds, 
        vmax = 1500, 
        step = 300
        )
     
     
    fig.align_ylabels()
     
    
    b.format_days_axes(
        ax[-1], 
        freq = 1
        )
    
    return fig 


def main():
    
    import core as c  
    import pandas as pd 
    

      
    start = dt.datetime(2021, 1, 23)
    end = dt.datetime(2021, 1, 29)
    
    
    if start.year != end.year:
        out = []
        for year in [start.year, end.year]:
            
            out.append(c.high_omni(year))
        df = pd.concat(out).sort_index()
    else:
        print(True)
        df = c.high_omni(start.year)
    
   
    df = b.sel_dates(df, start, end)
     
    fig = plot_high_resolution(df)
    

   
    
main()