from config.config import OUTPUT_FILE

def export_data(df):
    df.to_csv(OUTPUT_FILE, index=False)