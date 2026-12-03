
import pandas as pd
import requests

BASE_URL = "https://dummyjson.com"


def extract_products():
    url = f"{BASE_URL}/products?limit=0"
    response = requests.get(url)
    response.raise_for_status()

    data = response.json()
    product_df = pd.DataFrame(data["products"])

    return product_df


def extract_users():
    url = f"{BASE_URL}/users?limit=0"
    response = requests.get(url)
    response.raise_for_status()

    data = response.json()
    user_df = pd.DataFrame(data["users"])

    return user_df


def extract_carts():
    url = f"{BASE_URL}/carts?limit=0"
    response = requests.get(url)
    response.raise_for_status()

    data = response.json()
    cart_df = pd.DataFrame(data["carts"])

    return cart_df
