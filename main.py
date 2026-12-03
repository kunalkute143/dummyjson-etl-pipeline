from etl.extract import extract_products, extract_users, extract_carts
from etl.transform import transform_products, transform_users, transform_carts
from etl.load import load_to_postgres


def run_pipeline():
    print("Starting ETL pipeline...")


    product_df = extract_products()
    user_df = extract_users()
    cart_df = extract_carts()


    print("starting transformation...")

    product_df = transform_products(product_df)
    user_df = transform_users(user_df)
    cart_df = transform_carts(cart_df)

    print("starting loading...")

    load_to_postgres(product_df, 'products')
    load_to_postgres(user_df, 'users')  
    load_to_postgres(cart_df, 'carts')


    print("ETL pipeline completed successfully.")



if __name__ == "__main__":
    run_pipeline()