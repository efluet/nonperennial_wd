
import pandas as pd


s32 = (pd.read_csv('../data/wildlife_cameras/102024/S32.csv')
       .assign(cam_id = 'S32',
               datetime = lambda x : pd.to_datetime(x['Date_Time'])))

s38 = (pd.read_csv('../data/wildlife_cameras/102024/S38.csv')
       .assign(cam_id = 'S38',
               datetime = lambda x : pd.to_datetime(x['Date_Time'])))

s63P = (pd.read_csv('../data/wildlife_cameras/102024/S63P.csv')
        .assign(cam_id = 'S63P',
               datetime = lambda x : pd.to_datetime(x['Date_Time'])))


df = pd.concat([s32, s38, s63P], axis=0)
df.info()


# Set 'date' as index and create a full date range
# df = df.set_index('datetime').asfreq('D')
# Reset index to make 'date' a column again and reset NaNs in gaps
# df = df.reset_index()

import pandas as pd
from plotnine import *
# from plotnine import ggplot, aes, geom_line

import matplotlib.pyplot as plt

import matplotlib.pyplot as plt
plt.ioff()

import matplotlib.pyplot as plt
plt.interactive(False)

# plot =
(
    ggplot(df)
    + geom_point(aes(x='datetime', y='Mid_M2F', color='cam_id'))

    + geom_vline(aes(xintercept=pd.to_datetime('2024-05-08 08:00:00')))

    # + scale_x_datetime(pd.to_datetime()
    # breaks=date_breaks('1 year'), labels=date_format('%Y'))
    + labs(x='Date', y='Wildlife camera; Predicted water presence')

    + guides(color=guide_legend(title=""))
    + theme_bw()
    + theme(legend_position=(0.95, 0.95),  # 'none',
            panel_grid_major=element_blank(),
            panel_grid_minor=element_blank())

    ).save('../output/figures/wildlife_cameras_2024.png',
       width=7, height=3, dpi=300, verbose = False)

