# Sales Data Analysis Dashboard

A full-stack data visualization application that transforms raw sales data into an interactive business intelligence dashboard. This project demonstrates the end-to-end process of data analysis, from data cleaning and processing to API development and frontend visualization.

![Dashboard Preview](https://via.placeholder.com/800x400?text=Dashboard+Preview)
*(Note: You can replace this image link with a screenshot of your actual dashboard)*

## 🚀 Features

*   **Data Processing Engine:** Python-based backend that cleans, normalizes, and aggregates raw CSV data.
*   **Interactive Dashboard:** React-based frontend with dynamic charts and KPIs.
*   **Key Metrics:**
    *   **KPI Cards:** Total Sales, Total Orders, Average Order Value.
    *   **Monthly Sales Trend:** Line chart visualizing revenue over time.
    *   **Top Products:** Bar chart highlighting best-selling product lines.
    *   **Customer Segments:** Pie chart showing sales distribution by country.
    *   **Deal Size Analysis:** Analysis of sales based on deal size (Small, Medium, Large).
*   **REST API:** Flask endpoints serving JSON data to the frontend.

## 🛠️ Tech Stack

*   **Frontend:** React.js, Vite, Tailwind CSS, Recharts
*   **Backend:** Python, Flask, Pandas
*   **Data:** CSV (Sales Data Sample)

## ⚙️ Installation & Run Guide

### Prerequisites
*   Node.js & npm
*   Python 3.x

### 1. Clone the Repository
```bash
git clone https://github.com/anshu-man26/Sales-Data-Visualizer.git
cd Sales-Data-Visualizer
```

### 2. Setup Backend
Navigate to the backend folder, install dependencies, and start the server.

```bash
cd backend
# Install dependencies
pip install -r requirements.txt

# Run the Flask server
python app.py
```
*The backend will run on `http://127.0.0.1:5000`*

### 3. Setup Frontend
Open a new terminal, navigate to the frontend folder, install dependencies, and start the React app.

```bash
cd frontend
# Install dependencies
npm install

# Run the development server
npm run dev
```
*The frontend will run on `http://localhost:5173` (or similar)*

## 📂 Project Structure

```
Sales-Data-Visualizer/
├── backend/
│   ├── app.py              # Flask API & Data Processing Logic
│   ├── requirements.txt    # Python dependencies
│   └── ...
├── frontend/
│   ├── src/
│   │   ├── components/     # React Components (Charts, KPI, Dashboard)
│   │   └── ...
│   └── ...
├── data/
│   └── sales_data_sample.csv  # Raw Dataset
└── README.md
```

## 📊 API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/api/kpi` | Returns total sales, orders, and avg order value |
| `GET` | `/api/monthly-sales` | Returns sales aggregated by month |
| `GET` | `/api/top-products` | Returns sales aggregated by product line |
| `GET` | `/api/customer-segments` | Returns sales aggregated by country |
| `GET` | `/api/sales-by-dealsize` | Returns sales aggregated by deal size |

## 📝 License

This project is open source and available under the [MIT License](LICENSE).
