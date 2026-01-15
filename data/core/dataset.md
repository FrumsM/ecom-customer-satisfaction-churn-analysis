# Dataset Overview
This dataset is a consolidated version of multiple Brazilian e-commerce and marketing datasets provided by Olist.
For full description of source datasets, see docs/dataset.md.

## Preprocessing
* Removed duplicates in geolocation and cities datasets.
* Aggregated geolocation data by ZIP code (mean latitude/longitude).
* Normalized city names (city_clean) using lowercase and unaccented characters.
* Corrected erroneous city row (sao vicente do serido) and updated IDHM value.
* Dropped redundant columns (_id except order_id, original city/state/ZIP codes).

## Dataset Merging

| Dataset | Key(s)
|------------|-------------|	
| Orders -> Items | order_id | 
| -> Payments | order_id |
| -> Reviews | order_id |
| -> Products | product_id | 
| -> Customers | customer_id | 
| -> Sellers | seller_id | 
| -> Product Category Translation | product_category_name |
| Customer Geolocation | customer_zip_code_prefix |
| Seller Geolocation | seller_zip_code_prefix | 
| Marketing Funnel | seller_id | 
| Customer City Info | customer_city, customer_state | 
| Seller City Info  | customer_city, customer_state | 

## Final Dataset
* **Rows** : 116,581
* **Columns**: 65

### **Columns and types:**
### Orders
| Column                         | Type    |
|--------------------------------|---------|
| order_status                    | object  |
| order_purchase_timestamp        | object  |
| order_approved_at               | object  |
| order_delivered_carrier_date    | object  |
| order_delivered_customer_date   | object  |
| order_estimated_delivery_date   | object  |
| shipping_limit_date             | object  |

### Payment
| Column                         | Type    |
|--------------------------------|---------|
| price                           | float64 |
| freight_value                   | float64 |
| payment_sequential              | int64   |
| payment_type                    | object  |
| payment_installments            | int64   |
| payment_value                   | float64 |

### Review
| Column                         | Type    |
|--------------------------------|---------|
| review_score                    | int64   |
| review_comment_title            | object  |
| review_comment_message          | object  |
| review_creation_date            | object  |
| review_answer_timestamp         | object  |

### Product
| Column                         | Type    |
|--------------------------------|---------|
| product_category_name           | object  |
| product_category_name_english   | object  |
| product_name_lenght             | float64 |
| product_description_lenght      | float64 |
| product_photos_qty              | float64 |
| product_weight_g                | float64 |
| product_length_cm               | float64 |
| product_height_cm               | float64 |
| product_width_cm                | float64 |

### Customer Geolocation
| Column                         | Type    |
|--------------------------------|---------|
| geolocation_customer_lat        | float64 |
| geolocation_customer_lng        | float64 |
| geolocation_customer_city       | object  |
| geolocation_customer_state      | object  |

### Seller Geolocation
| Column                         | Type    |
|--------------------------------|---------|
| geolocation_seller_lat          | float64 |
| geolocation_seller_lng          | float64 |
| geolocation_seller_city         | object  |
| geolocation_seller_state        | object  |

### Marketing Funnel
| Column                         | Type    |
|--------------------------------|---------|
| first_contact_date              | object  |
| origin                          | object  |
| won_date                        | object  |
| business_segment                | object  |
| lead_type                       | object  |
| lead_behaviour_profile          | object  |
| has_company                     | object  |
| has_gtin                        | object  |
| average_stock                   | object  |
| business_type                   | object  |
| declared_product_catalog_size   | float64 |
| declared_monthly_revenue        | float64 |

### Customer City Info
| Column                         | Type    |
|--------------------------------|---------|
| customer_city_population        | float64 |
| customer_city_ibge_15-59        | float64 |
| customer_city_IDHM              | float64 |
| customer_city_area              | float64 |
| customer_city_rural_urban       | object  |
| customer_city_gva_services      | float64 |
| customer_city_gva_public        | float64 |
| customer_city_GDP               | float64 |
| customer_city_GDP_capita        | float64 |

### Seller City Info
| Column                         | Type    |
|--------------------------------|---------|
| seller_city_population          | float64 |
| seller_city_ibge_15-59          | float64 |
| seller_city_IDHM                | float64 |
| seller_city_area                | float64 |
| seller_city_rural_urban         | object  |
| seller_city_gva_services        | float64 |
| seller_city_gva_public          | float64 |
| seller_city_GDP                 | float64 |
| seller_city_GDP_capita          | float64 |
