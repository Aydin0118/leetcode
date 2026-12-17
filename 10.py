import pandas as pd

def find_products(products: pd.DataFrame) -> pd.DataFrame:
    m= (products["low_fats"]=="Y") & (products["recyclable"]=="Y")
    return products.loc[m,["product_id"]]