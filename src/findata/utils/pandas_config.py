import pandas as pd

def set_pandas_display_options():
    """
    设置pandas显示选项，确保DataFrame完整显示，不会被折叠
    """
    pd.set_option('display.max_rows', None)
    pd.set_option('display.max_columns', None)
    pd.set_option('display.width', None)
    pd.set_option('display.max_colwidth', None)
    pd.set_option('display.expand_frame_repr', False)

