/**
 * Dashboard Page Component
 */
import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import WalletBalance from '../components/WalletBalance';
import NINValidationCard from '../components/NINValidationCard';
import TransactionHistory from '../components/TransactionHistory';
import './Dashboard.css';

const Dashboard = () => {
    const { user, logout } = useAuth();
    const navigate = useNavigate();
    const [refreshKey, setRefreshKey] = useState(0);

    const handleLogout = () => {
        logout();
        navigate('/login');
    };

    const handleValidationComplete = () => {
        // Refresh wallet and transactions
        setRefreshKey(prev => prev + 1);
    };

    return (
        <div className="dashboard">
            <nav className="dashboard-nav glass-card">
                <div className="nav-brand">
                    <h1 className="gradient-text">RandaFrame</h1>
                </div>
                <div className="nav-user">
                    <span className="user-name">{user?.name || user?.username}</span>
                    <button className="btn btn-secondary btn-sm" onClick={handleLogout}>
                        Logout
                    </button>
                </div>
            </nav>

            <div className="dashboard-content container">
                <div className="dashboard-header">
                    <h2>Welcome, {user?.name || user?.username}!</h2>
                    <p className="text-muted">Manage your NIN validations and wallet</p>
                </div>

                <div className="dashboard-grid">
                    <div className="dashboard-sidebar">
                        <WalletBalance key={`wallet-${refreshKey}`} />
                    </div>

                    <div className="dashboard-main">
                        <NINValidationCard onValidationComplete={handleValidationComplete} />
                        <div className="mt-4">
                            <TransactionHistory key={`transactions-${refreshKey}`} />
                        </div>
                    </div>
                </div>
            </div>
        </div>
    );
};

export default Dashboard;
