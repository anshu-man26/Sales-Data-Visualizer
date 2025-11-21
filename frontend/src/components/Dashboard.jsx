import React, { useEffect, useState } from 'react';
import axios from 'axios';
import KPI from './KPI';
import { MonthlySalesChart, TopProductsChart, CustomerSegmentsChart, DealSizeChart } from './Charts';

const Dashboard = () => {
  const [kpiData, setKpiData] = useState(null);
  const [monthlySales, setMonthlySales] = useState([]);
  const [topProducts, setTopProducts] = useState([]);
  const [customerSegments, setCustomerSegments] = useState([]);
  const [dealSizeData, setDealSizeData] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const fetchData = async () => {
      try {
        const baseUrl = 'http://127.0.0.1:5000/api';
        
        const [kpiRes, monthlyRes, productsRes, segmentsRes, dealSizeRes] = await Promise.all([
          axios.get(`${baseUrl}/kpi`),
          axios.get(`${baseUrl}/monthly-sales`),
          axios.get(`${baseUrl}/top-products`),
          axios.get(`${baseUrl}/customer-segments`),
          axios.get(`${baseUrl}/sales-by-dealsize`)
        ]);

        setKpiData(kpiRes.data);
        setMonthlySales(monthlyRes.data);
        setTopProducts(productsRes.data);
        setCustomerSegments(segmentsRes.data);
        setDealSizeData(dealSizeRes.data);
        setLoading(false);
      } catch (err) {
        console.error("Error fetching data:", err);
        setError("Failed to load dashboard data. Ensure backend is running.");
        setLoading(false);
      }
    };

    fetchData();
  }, []);

  if (loading) return <div className="p-8 text-center">Loading Dashboard...</div>;
  if (error) return <div className="p-8 text-center text-red-500">{error}</div>;

  return (
    <div className="min-h-screen bg-gray-100 p-8">
      <header className="mb-8">
        <h1 className="text-3xl font-bold text-gray-800">Sales Data Analysis Dashboard</h1>
        <p className="text-gray-600">Overview of sales performance, trends, and customer insights</p>
      </header>

      {/* KPI Section */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
        <KPI title="Total Sales" value={kpiData?.total_sales} prefix="$" />
        <KPI title="Total Orders" value={kpiData?.total_orders} />
        <KPI title="Avg Order Value" value={kpiData?.avg_order_value?.toFixed(2)} prefix="$" />
      </div>

      {/* Charts Section */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-8 mb-8">
        <MonthlySalesChart data={monthlySales} />
        <TopProductsChart data={topProducts} />
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
        <CustomerSegmentsChart data={customerSegments} />
        <DealSizeChart data={dealSizeData} />
      </div>
    </div>
  );
};

export default Dashboard;
