# 1. Business Overview KPIs
KPI_QUERY = """
SELECT 
    (SELECT ROUND(SUM(payment_value), 2) FROM order_payments) AS total_revenue,
    (SELECT COUNT(DISTINCT order_id) FROM orders) AS total_orders,
    (SELECT COUNT(DISTINCT customer_unique_id) FROM customers) AS total_customers,
    (SELECT COUNT(DISTINCT seller_id) FROM sellers) AS total_sellers,
    (SELECT ROUND(AVG(payment_value), 2) FROM order_payments) AS avg_order_value,
    (SELECT ROUND(AVG(review_score), 2) FROM order_reviews) AS avg_review_score;
"""

# 2. Monthly Revenue Trend (CTE + Window Function)
MONTHLY_SALES_QUERY = """
WITH monthly_sales AS (
    SELECT 
        DATE_FORMAT(o.order_purchase_timestamp, '%%Y-%%m') AS order_month,
        ROUND(SUM(p.payment_value), 2) AS monthly_revenue,
        COUNT(DISTINCT o.order_id) AS order_count
    FROM orders o
    JOIN order_payments p ON o.order_id = p.order_id
    WHERE o.order_status = 'delivered'
    GROUP BY order_month
)
SELECT 
    order_month,
    monthly_revenue,
    order_count,
    LAG(monthly_revenue) OVER (ORDER BY order_month) AS prev_month_revenue
FROM monthly_sales
ORDER BY order_month;
"""

# 3. Top 10 Product Categories (Multiple Joins + GROUP BY + HAVING)
TOP_CATEGORIES_QUERY = """
SELECT 
    COALESCE(ct.product_category_name_english, p.product_category_name, 'Unknown') AS category_name,
    COUNT(DISTINCT oi.order_id) AS total_orders,
    ROUND(SUM(oi.price), 2) AS total_revenue
FROM order_items oi
JOIN products p ON oi.product_id = p.product_id
LEFT JOIN category_translation ct ON p.product_category_name = ct.product_category_name
GROUP BY category_name
HAVING total_revenue > 10000
ORDER BY total_revenue DESC
LIMIT 10;
"""

# 4. Sales by State
STATE_SALES_QUERY = """
SELECT 
    c.customer_state,
    COUNT(DISTINCT o.order_id) AS total_orders,
    ROUND(SUM(p.payment_value), 2) AS total_sales
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
JOIN order_payments p ON o.order_id = p.order_id
GROUP BY c.customer_state
ORDER BY total_sales DESC
LIMIT 10;
"""

# 5. Customer Segmentation (Repeat vs New)
CUSTOMER_TYPE_QUERY = """
WITH customer_orders AS (
    SELECT 
        c.customer_unique_id,
        COUNT(o.order_id) AS order_count
    FROM customers c
    JOIN orders o ON c.customer_id = o.customer_id
    GROUP BY c.customer_unique_id
)
SELECT 
    CASE WHEN order_count = 1 THEN 'New Customer' ELSE 'Repeat Customer' END AS customer_type,
    COUNT(*) AS customer_count
FROM customer_orders
GROUP BY customer_type;
"""

# 6. Top 10 Sellers (Joins + Window Function RANK)
TOP_SELLERS_QUERY = """
SELECT 
    s.seller_id,
    s.seller_state,
    COUNT(DISTINCT oi.order_id) AS total_orders,
    ROUND(SUM(oi.price), 2) AS seller_revenue,
    ROUND(AVG(r.review_score), 2) AS avg_rating,
    RANK() OVER (ORDER BY SUM(oi.price) DESC) AS seller_rank
FROM sellers s
JOIN order_items oi ON s.seller_id = oi.seller_id
LEFT JOIN order_reviews r ON oi.order_id = r.order_id
GROUP BY s.seller_id, s.seller_state
LIMIT 10;
"""

# 7. Delivery Performance & Customer Satisfaction
DELIVERY_ANALYSIS_QUERY = """
SELECT 
    CASE 
        WHEN o.order_delivered_customer_date <= o.order_estimated_delivery_date THEN 'On-Time'
        ELSE 'Delayed'
    END AS delivery_status,
    COUNT(DISTINCT o.order_id) AS order_count,
    ROUND(AVG(DATEDIFF(o.order_delivered_customer_date, o.order_purchase_timestamp)), 1) AS avg_delivery_days,
    ROUND(AVG(r.review_score), 2) AS avg_review_score
FROM orders o
LEFT JOIN order_reviews r ON o.order_id = r.order_id
WHERE o.order_status = 'delivered' 
  AND o.order_delivered_customer_date IS NOT NULL
GROUP BY delivery_status;
"""

# 8. Review Score Distribution
REVIEW_DIST_QUERY = """
SELECT 
    review_score,
    COUNT(*) AS total_reviews
FROM order_reviews
GROUP BY review_score
ORDER BY review_score DESC;

"""