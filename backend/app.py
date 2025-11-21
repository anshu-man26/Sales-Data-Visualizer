from flask import Flask, jsonify
from flask_cors import CORS
import csv
import os
from datetime import datetime
from collections import defaultdict

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})

# Path to the CSV file
DATA_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'sales_data_sample.csv')

def load_data():
    data = []
    encodings = ['ISO-8859-1', 'utf-8', 'cp1252']
    
    for encoding in encodings:
        try:
            with open(DATA_PATH, mode='r', encoding=encoding) as csvfile:
                reader = csv.DictReader(csvfile)
                for row in reader:
                    # Parse numeric fields
                    try:
                        row['SALES'] = float(row['SALES'])
                    except ValueError:
                        row['SALES'] = 0.0
                        
                    try:
                        row['QUANTITYORDERED'] = float(row['QUANTITYORDERED'])
                    except ValueError:
                        row['QUANTITYORDERED'] = 0.0
                        
                    # Parse date
                    # Format in CSV: 2/24/2003 0:00
                    try:
                        row['ORDERDATE_DT'] = datetime.strptime(row['ORDERDATE'], '%m/%d/%Y %H:%M')
                    except ValueError:
                        # Try another format or ignore
                        row['ORDERDATE_DT'] = None
                        
                    data.append(row)
            break # Success
        except UnicodeDecodeError:
            continue
            
    return data

@app.route('/api/kpi')
def get_kpi():
    data = load_data()
    total_sales = sum(row['SALES'] for row in data)
    # Count unique orders
    orders = set(row['ORDERNUMBER'] for row in data)
    total_orders = len(orders)
    avg_order_value = total_sales / total_orders if total_orders else 0
    
    return jsonify({
        'total_sales': total_sales,
        'total_orders': total_orders,
        'avg_order_value': avg_order_value
    })

@app.route('/api/monthly-sales')
def get_monthly_sales():
    data = load_data()
    # Group by Year-Month
    monthly_sales = defaultdict(float)
    
    for row in data:
        if row['ORDERDATE_DT']:
            key = row['ORDERDATE_DT'].strftime('%Y-%m')
            monthly_sales[key] += row['SALES']
            
    # Convert to list and sort
    result = [{'YearMonth': k, 'SALES': v} for k, v in monthly_sales.items()]
    result.sort(key=lambda x: x['YearMonth'])
    
    return jsonify(result)

@app.route('/api/top-products')
def get_top_products():
    data = load_data()
    # Group by Product Line
    product_sales = defaultdict(float)
    
    for row in data:
        product_sales[row['PRODUCTLINE']] += row['SALES']
        
    # Sort and take top
    result = [{'PRODUCTLINE': k, 'SALES': v} for k, v in product_sales.items()]
    result.sort(key=lambda x: x['SALES'], reverse=True)
    
    return jsonify(result)

@app.route('/api/customer-segments')
def get_customer_segments():
    data = load_data()
    # Group by Country
    country_sales = defaultdict(float)
    
    for row in data:
        country_sales[row['COUNTRY']] += row['SALES']
        
    result = [{'COUNTRY': k, 'SALES': v} for k, v in country_sales.items()]
    result.sort(key=lambda x: x['SALES'], reverse=True)
    
    return jsonify(result)

@app.route('/api/sales-by-dealsize')
def get_sales_by_dealsize():
    data = load_data()
    # Group by Deal Size
    dealsize_sales = defaultdict(float)
    
    for row in data:
        dealsize_sales[row['DEALSIZE']] += row['SALES']
        
    result = [{'DEALSIZE': k, 'SALES': v} for k, v in dealsize_sales.items()]
    # Sort by specific order if needed, or just by value
    # Small, Medium, Large usually
    order = {'Small': 1, 'Medium': 2, 'Large': 3}
    result.sort(key=lambda x: order.get(x['DEALSIZE'], 0))
    
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
