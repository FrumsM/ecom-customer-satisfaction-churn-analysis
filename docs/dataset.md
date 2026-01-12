# Dataset Description		
		
## Data Sources		
1. Brazilian E-Commerce Public Dataset by Olist

This is a Brazilian ecommerce public dataset of orders made at Olist Store. The dataset has information of 100k orders from 2016 to 2018 made at multiple marketplaces in Brazil

Source: https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce	

2. Marketing Funnel by Olist

This is a marketing funnel dataset from sellers that filled-in requests of contact to sell their products on Olist Store. The dataset has information of 8k Marketing Qualified Leads (MQLs) that requested contact between Jun. 1st 2017 and Jun 1st 2018. They were randomly sampled from the total of MQLs.
	
Source: https://www.kaggle.com/datasets/olistbr/marketing-funnel-olist

3. Translated Olist E-Commerce Reviews

Modified from Brazilian E-Commerce Public Dataset by Olist. Replaced original Portuguese columns with English translations: review_comment_title (translated via Google Cloud API), review_comment_message (translated via Google Cloud API)

Source: https://www.kaggle.com/datasets/pavelgrigoryev/olist-order-reviews-translated

4. Brazilian Cities

This dataset is a compilation of several publicly available information about Brazilian Municipalities.

Source: https://www.kaggle.com/datasets/crisparada/brazilian-cities?select=BRAZIL_CITIES_REV2022.CSV
		
## Datasets Overview		
1. Brazilian E-Commerce Public Dataset by Olist
   
- Customers Dataset  
- Geolocation Dataset  
- Order Items Dataset  
- Payments Dataset  
- Order Reviews Dataset  
- Order Dataset  
- Products Dataset  
- Sellers Dataset  
- Category Name Translation

2. Marketing Funnel by Olist
   
- Closed Deals Dataset  
- Marketing Qualified Leads  

3. Olist Order Reviews Translated

- Order Reviews Dataset Translated

4. Brazilian Cities

- Brazil Cities Rev2022
   
## Dataset 1: Customers Dataset					
- **Source:** https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce  		
- **Rows:** 99441  
- **Columns:** 5  		
- **Description:** Information about the customer and its location  		
### Columns Description		
| Column name | Description | Type		
|------------|-------------|-------------|		
| customer_id        | key to the orders dataset        | UUID         |	
| customer_unique_id        | unique identifier of a customer        | UUID         |	
| customer_zip_code_prefix        | first five digits of customer zip code        | Integer         |	
| customer_city        | customer city name        | String         |	
| customer_state        | customer state        | String         |	

## Dataset 2: Geolocation Dataset		
- **Source:** https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce  		
- **Rows:** 1000163  	
- **Columns:** 5  		
- **Description:** Brazilian zip codes and its lat/lng coordinates. 	
### Columns Description		
| Column name | Description | Type		
|------------|-------------|-------------|		
| geolocation_zip_code_prefix        | first 5 digits of zip code        | Integer         |
| geolocation_lat        | latitude        | Float         |
| geolocation_lng        | longitude        | Float         |
| geolocation_city        | city name        | String         |	
| geolocation_state        | state        | String         |

## Dataset 3: Order Items Dataset		
- **Source:** https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce	  	
- **Rows:** 112650  	
- **Columns:** 7  		
- **Description:** Data about the items purchased within each order  	
### Columns Description	
| Column name | Description | Type |
|------------|-------------|------|
| order_id | order unique identifier | UUID |
| order_item_id | sequential number identifying number of items included in the same order | Integer |
| product_id | product unique identifier | UUID |
| seller_id | seller unique identifier | UUID |
| shipping_limit_date | shows the seller shipping limit date for handling the order over to the logistic partner | DateTime |
| price | item price | Float |
| freight_value | item freight value item (if an order has more than one item the freight value is splitted between items) | Float |
		
## Dataset 4: Payments Dataset  		
- **Source:** https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce		
- **Rows:** 103886  	
- **Columns:** 5  		
- **Description:** Data about the orders payment options.
### Columns Description	
| Column name | Description | Type |
|------------|-------------|------|
| order_id | unique identifier of an order | UUID |
| payment_sequential | sequence number for orders paid with multiple payment methods | Integer |
| payment_type | method of payment chosen by the customer | String |
| payment_installments | number of installments chosen by the customer | Integer |
| payment_value | transaction value | Float |

## Dataset 5: Order Reviews Dataset		
- **Source:** https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce  	  	
- **Rows:** 99224  	
- **Columns:** 7  		
- **Description:** Data about the reviews made by the customers.
### Columns Description	
| Column name | Description | Type |
|------------|-------------|------|
| review_id | unique review identifier | UUID |
| order_id | unique order identifier | UUID |
| review_score | note ranging from 1 to 5 given by the customer on a satisfaction survey | Integer |
| review_comment_title | comment title from the review left by the customer, in Portuguese | String |
| review_comment_message | comment message from the review left by the customer, in Portuguese | String |
| review_creation_date | date in which the satisfaction survey was sent to the customer | DateTime |
| review_answer_timestamp | satisfaction survey answer timestamp | DateTime |

## Dataset 6: Order Dataset  		
- **Source:** https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce  		
- **Rows:** 99441  	
- **Columns:** 8  	
- **Description:** The core dataset. All other information can be linked to each order.
### Columns Description	
| Column name | Description | Type |
|------------|-------------|------|
| order_id | unique identifier of the order | UUID |
| customer_id | key to the customer dataset; each order has a unique customer id | UUID |
| order_status | reference to the order status (delivered, shipped, etc) | String |
| order_purchase_timestamp | purchase timestamp | DateTime |
| order_approved_at | payment approval timestamp | DateTime |
| order_delivered_carrier_date | order posting timestamp; when it was handled to the logistic partner | DateTime |
| order_delivered_customer_date | actual order delivery date to the customer | DateTime |
| order_estimated_delivery_date | estimated delivery date informed to the customer at the purchase moment | DateTime |

## Dataset 7: Products Dataset  		
- **Source:** https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce  		
- **Rows:** 32951  	
- **Columns:** 9  		
- **Description:** Data about the products sold by Olist.
### Columns Description	
| Column name | Description | Type |
|------------|-------------|------|
| product_id | unique product identifier | UUID |
| product_category_name | root category of the product, in Portuguese | String |
| product_name_length | number of characters extracted from the product name | Float |
| product_description_length | number of characters extracted from the product description | Float |
| product_photos_qty | number of product published photos | Float |
| product_weight_g | product weight measured in grams | Float |
| product_length_cm | product length measured in centimeters | Float |
| product_height_cm | product height measured in centimeters | Float |
| product_width_cm | product width measured in centimeters | Float |

## Dataset 8: Sellers Dataset  		
- **Source:** https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce  	
- **Rows:** 3095  	
- **Columns:** 4  		
- **Description:** Data about the sellers that fulfilled orders made at Olist.
### Columns Description	
| Column name | Description | Type |
|------------|-------------|------|
| seller_id | seller unique identifier | UUID |
| seller_zip_code_prefix | first 5 digits of seller zip code | Integer |
| seller_city | seller city name | String |
| seller_state | seller state | String |

## Dataset 9: Category Name Translation		
- **Source:** https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce  		
- **Rows:** 71  	
- **Columns:** 2  		
- **Description:** Translates the product_category_name to English.
### Columns Description	
| Column name | Description | Type |
|------------|-------------|------|
| product_category_name | category name in Portuguese | String |
| product_category_name_english | category name in English | String |

## Dataset 10:  Closed Deals Dataset  
- **Source:** https://www.kaggle.com/datasets/olistbr/marketing-funnel-olist  		
- **Rows:** 842  	
- **Columns:** 14  		
- **Description:** After a qualified lead fills in a form at a landing page he is contacted by a Sales Development Representative. At this step some information is checked and more information about the lead is gathered.
### Columns Description	
| Column name | Description | Type |
|------------|-------------|------|
| mql_id | Marketing Qualified Lead id | UUID |
| seller_id | Seller id | UUID |
| sdr_id | Sales Development Representative id | UUID |
| sr_id | Sales Representative id | UUID |
| won_date | Date the deal was closed | DateTime |
| business_segment | Lead business segment (informed on contact) | String |
| lead_type | Lead type (informed on contact) | String |
| lead_behaviour_profile | Lead behaviour profile identified by SDR on contact | String |
| has_company | Whether the lead has a company (formal documentation) | Boolean |
| has_gtin | Whether the lead has Global Trade Item Number (barcode) for his products | Boolean |
| average_stock | Lead declared average stock (informed on contact) | Integer |
| business_type | Type of business (reseller/manufacturer/etc.) | String |
| declared_product_catalog_size | Lead declared catalog size (informed on contact) | Float |
| declared_monthly_revenue | Lead declared estimated monthly revenue (informed on contact) | Float |

## Dataset 11:  Marketing Qualified Leads  
- **Source:** https://www.kaggle.com/datasets/olistbr/marketing-funnel-olist  		
- **Rows:** 8000  	
- **Columns:** 4  		
- **Description:** After a lead fills in a form at a landing page, a filter is made to select the ones that are qualified to sell their products at Olist. They are the Marketing Qualified Leads (MQLs).
### Columns Description	
| Column name | Description | Type |
|------------|-------------|------|
| mql_id | Marketing Qualified Lead id | UUID |
| first_contact_date | Date of the first contact solicitation | DateTime |
| landing_page_id | Landing page id where the lead was acquired | UUID |
| origin | Type of media where the lead was acquired | String |

## Dataset 12:  Translated Olist E-Commerce Reviews  
- **Source:** https://www.kaggle.com/datasets/pavelgrigoryev/olist-order-reviews-translated  		
- **Rows:** 100000  	
- **Columns:** 7  		
- **Description:** Replaced original Portuguese columns with English translations.
### Columns Description	 
| Column name | Description | Type |
|------------|-------------|------|
| review_id | unique review identifier | UUID |
| order_id | unique order identifier | UUID |
| review_score | note ranging from 1 to 5 given by the customer on a satisfaction survey | Integer |
| review_comment_title | comment title from the review left by the customer, in Portuguese | String |
| review_comment_message | comment message from the review left by the customer, in Portuguese | String |
| review_creation_date | date in which the satisfaction survey was sent to the customer | DateTime |
| review_answer_timestamp | satisfaction survey answer timestamp | DateTime |

## Dataset 13:  Brazilian Cities Dataset  
- **Source:** https://www.kaggle.com/datasets/crisparada/brazilian-cities?select=BRAZIL_CITIES_REV2022.CSV  		
- **Rows:** 5578  	
- **Columns:** 81 (used 10)  		
- **Description:** Key socio-economic indicators for Brazilian municipalities, focusing on development, economy, and demography.
### Columns Description	 
| Column name | Description | Type |
|------------|-------------|------|
| CITY | Name of the City | String |
| IDHM | HDI Human Development Index (0-1 scale) | Float |
| GDP_CAPITA | Gross Domestic Product per capita | Float |
| GVA_SERVICES | Gross Value Added - Services | Integer |
| RURAL_URBAN | Rural or Urban Tipology | String |
| IBGE_RES_POP | Total resident population | Integer |
| IBGE_15-59 | Working-age population (15-59 years) | Integer |
| GVA_PUBLIC | Gross Value Added - Public Services | Integer |
| GDP | Total Gross Domestic Product | Integer |
| AREA | Municipality area in square kilometers | Float |


## Dataset Relationships
**Figure 1. Brazilian E-Commerce Public Dataset by Olist Data Schema**  
![Data Schema 1](../images/Main%20Data%20schema.png)

**Figure 2. Marketing Funnel Data Schema**  
![Data Schema 2](../images/Marketing%20Funnel%20schema.png)


## Target Variable
Customer Satisfaction (CSAT)
- **Description:** Customer satisfaction score based on post-purchase reviews
- **Source:** Translated Olist E-Commerce Reviews
- **Original field:** review_score
- **Scale:** Discrete, from 1 to 5
