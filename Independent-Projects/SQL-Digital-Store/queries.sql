-- name: kpis
SELECT COUNT(*) AS invoices, COUNT(DISTINCT CustomerId) AS customers,
       ROUND(SUM(Total), 2) AS revenue,
       ROUND(AVG(Total), 2) AS average_invoice_value
FROM Invoice;

-- name: reconciliation
SELECT ROUND((SELECT SUM(Total) FROM Invoice), 2) AS invoice_total,
       ROUND((SELECT SUM(UnitPrice * Quantity) FROM InvoiceLine), 2) AS line_total;

-- name: country_sales
SELECT BillingCountry AS country, COUNT(*) AS invoices,
       ROUND(SUM(Total), 2) AS revenue
FROM Invoice
GROUP BY BillingCountry
ORDER BY revenue DESC;

-- name: monthly_sales
WITH monthly AS (
    SELECT strftime('%Y-%m', InvoiceDate) AS month,
           COUNT(*) AS invoices, ROUND(SUM(Total), 2) AS revenue
    FROM Invoice
    GROUP BY strftime('%Y-%m', InvoiceDate)
), comparison AS (
    SELECT *, LAG(revenue) OVER (ORDER BY month) AS previous_month
    FROM monthly
)
SELECT *, ROUND(100.0 * (revenue - previous_month) /
                NULLIF(previous_month, 0), 2) AS change_pct
FROM comparison
ORDER BY month;

-- name: repeat_customers
WITH frequency AS (
    SELECT CustomerId, COUNT(*) AS orders
    FROM Invoice GROUP BY CustomerId
)
SELECT COUNT(*) AS purchasing_customers,
       SUM(CASE WHEN orders > 1 THEN 1 ELSE 0 END) AS repeat_customers,
       ROUND(100.0 * AVG(CASE WHEN orders > 1 THEN 1.0 ELSE 0.0 END), 2) AS repeat_pct
FROM frequency;

-- name: genre_sales
SELECT g.Name AS genre, SUM(il.Quantity) AS units,
       ROUND(SUM(il.UnitPrice * il.Quantity), 2) AS revenue
FROM InvoiceLine il
JOIN Track t ON t.TrackId = il.TrackId
JOIN Genre g ON g.GenreId = t.GenreId
GROUP BY g.GenreId, g.Name
ORDER BY revenue DESC;
