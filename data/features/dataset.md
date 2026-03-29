# Dataset Overview
This dataset is a processed version of multiple Brazilian e-commerce and marketing datasets provided by Olist.
For full description of source datasets, see docs/dataset.md.

## Preprocessing

* Filled missing coordinates and city statistics using hierarchical imputation (city mean, state mean, neighbor state) and BallTree (KNN) for rural/urban classification.
* Corrected erroneous or zero-value demographic data for specific cities using external sources.
* Replaced missing values in marketing/review columns with placeholders ("Did not provide data", "No comment") and imputed missing product dimensions using category averages.
* Converted timestamp columns to datetime objects and categorical features to category type; translated Portuguese values to English.
* Extracted temporal features (year, month, season) and created logic flags for inconsistent dates (early_purchase, early_csat, early_delivered).
* Added new engineered features: total_delivery_days — total days from purchase to delivery, delivery_delay — days beyond estimated delivery date (negative = early), not_delivered — flag for undelivered orders, shipping_delay — flag for delays in carrier handoff.

| Column                         | Info    |
|--------------------------------|---------|
| total_delivery_days                | total days from purchase to delivery |
| delivery_delay               | days beyond estimated delivery date (negative = early)  |
| not_delivered                | flag for undelivered orders |
| shipping_delay                | flag for delays in carrier handoff |
| distance_km                | distance between seller and buyer |
| customer_region                | customer's region from state |

## Final Dataset
* **Rows** : 116,580
* **Columns**: 69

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
| total_delivery_days             | float64 |
| delivery_delay                  | float64 |
| shipping_delay                  | int32   |
| distance_km                     | float64 |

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
| customer_region                 | object  |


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
| business_type                   | object  |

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

### Delivery & Satisfaction Flags
| Column                         | Type    |
|--------------------------------|---------|
| early_delivered         | int64 |
| early_csat          | int64 |
| early_purchase                | int64 |
| not_delivered                | int32 |