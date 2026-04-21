import pandas as pd
from sklearn.utils import resample

def load_confirmed_data(filepath='data/confirmed.csv'):
    # Loading ignoring lines that begin with #
    confirmed_df = pd.read_csv(filepath, comment='#', delimiter='\t')
    
    def remove_missing(f, df):
        count = len(df[df[f].isnull()])
        if count/len(df) > 0.4:
            return True
        return False

    missing_values = [x for x in confirmed_df.columns if remove_missing(x, confirmed_df)]
    confirmed_df_filtered = confirmed_df.drop(missing_values, axis=1)
    confirmed_df_filtered = confirmed_df_filtered[confirmed_df_filtered['default_flag'] != 0]
    
    return confirmed_df_filtered

def load_catalog_data(filepath='data/phl_exoplanet_catalog_2019.csv'):
    return pd.read_csv(filepath)

def balance_dataset(df, target_col='P_HABITABLE', random_state=12345):
    no = df[df[target_col] == 0]
    yes_cons = df[df[target_col] == 1]
    yes_opti = df[df[target_col] == 2]
    
    yes_cons_oversampled = resample(yes_cons, replace=True, n_samples=len(no), random_state=random_state)
    yes_opti_oversampled = resample(yes_opti, replace=True, n_samples=len(no), random_state=random_state)
    
    oversampled = pd.concat([no, yes_cons_oversampled, yes_opti_oversampled])
    return oversampled
