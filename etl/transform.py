import pandas as pd

def transform_products(product_df):
    df = product_df.copy()
    print(df.columns.tolist())

    

    ddf = product_df.copy()

    df = df.rename(columns={
          'id': 'product_id',
    'title': 'product_title',
    'description': 'product_description',
    'price': 'product_price',
    'discountPercentage': 'product_discount_percentage',
    'rating': 'product_rating',
    'stock': 'product_stock',
    'brand': 'product_brand',
    'category': 'product_category'
     })

    df = df[[
        'product_id', 'product_title', 'product_description', 'product_price',
             'product_discount_percentage', 'product_rating', 'product_stock',
             'product_brand', 'product_category']]

    df['product_price'] = df['product_price'].astype(float)
    df['product_discount_percentage'] = df['product_discount_percentage'].astype(float)
    df['product_rating'] = df['product_rating'].astype(float)



    return df

def transform_users(user_df):
    df = user_df.copy()

    df['first_name'] = df['firstName']
    df['last_name'] = df['lastName']    

    df['street'] = df['address'].apply(lambda x: x.get('address'))
    df['city'] = df['address'].apply(lambda x: x.get('city'))
    df['state'] = df['address'].apply(lambda x: x.get('state'))
    df['postal_code'] = df['address'].apply(lambda x: x.get('postalCode'))

    df['company_name'] = df['company'].apply(lambda x: x.get('name'))
    df['company_department'] = df['company'].apply(lambda x: x.get('department'))

    df = df.rename(columns={
        'id': 'user_id',    
    'first_name': 'user_firstname',
    'last_name': 'user_lastname',  
    'street': 'user_street',
    'city': 'user_city',
    'state': 'user_state',
    'postal_code': 'user_postal_code',
    'company_name': 'user_company_name',
    'company_department': 'user_company_department'
})

    df = df[[
        'user_id', 'user_firstname', 'user_lastname', 'user_street',
        'user_city', 'user_state', 'user_postal_code', 'user_company_name',
        'user_company_department'
    ]]

    return df


def transform_carts(cart_df):
    df = cart_df.copy()

    df = df.rename(columns={
        'id': 'cart_id',
        'userId': 'cart_user_id',
        'total': 'cart_total',
        'discountedTotal': 'cart_discounted_total',
        'totalProducts': 'cart_total_products',
        'totalQuantity': 'cart_total_quantity'
    })

    df = df[[
        'cart_id', 'cart_user_id', 'cart_total', 'cart_discounted_total',
        'cart_total_products', 'cart_total_quantity'
    ]]

    df['cart_total'] = df['cart_total'].astype(float)
    df['cart_discounted_total'] = df['cart_discounted_total'].astype(float)

    return df



