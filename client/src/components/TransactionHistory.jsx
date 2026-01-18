/**
 * Transaction History Component
 */
import React, { useState, useEffect } from 'react';
import { walletAPI } from '../services/api';
import { useAuth } from '../context/AuthContext';
import GlassCard from './GlassCard';
import './TransactionHistory.css';

const TransactionHistory = () => {
    const { user } = useAuth();
    const [transactions, setTransactions] = useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState('');

    useEffect(() => {
        fetchTransactions();
    }, []);

    const fetchTransactions = async () => {
        try {
            setLoading(true);
            setError('');
            const response = await walletAPI.getTransactions(user.username);
            if (response.status === '00') {
                setTransactions(response.data || []);
            }
        } catch (err) {
            setError('Failed to load transaction history');
        } finally {
            setLoading(false);
        }
    };

    const getStatusColor = (status) => {
        return status === 'successful' ? 'var(--success)' : 'var(--error)';
    };

    return (
        <GlassCard className="transaction-history">
            <div className="history-header">
                <h3>Transaction History</h3>
                <button className="btn-refresh" onClick={fetchTransactions} disabled={loading}>
                    🔄
                </button>
            </div>

            {loading ? (
                <div className="history-loading">
                    <div className="spinner"></div>
                </div>
            ) : error ? (
                <div className="history-error text-error">{error}</div>
            ) : transactions.length === 0 ? (
                <div className="history-empty text-muted">
                    No transactions yet
                </div>
            ) : (
                <div className="transactions-list">
                    {transactions.map((tx, index) => (
                        <div key={index} className="transaction-item fade-in">
                            <div className="tx-header">
                                <span className="tx-type">{tx.type}</span>
                                <span
                                    className="tx-status"
                                    style={{ color: getStatusColor(tx.status) }}
                                >
                                    {tx.status}
                                </span>
                            </div>

                            <div className="tx-details">
                                <div className="tx-detail">
                                    <span className="tx-label">Transaction ID:</span>
                                    <span className="tx-value">{tx.transaction_id}</span>
                                </div>
                                <div className="tx-detail">
                                    <span className="tx-label">Date:</span>
                                    <span className="tx-value">{tx.created}</span>
                                </div>
                                <div className="tx-detail">
                                    <span className="tx-label">Amount:</span>
                                    <span className="tx-value">₦{tx.amount}</span>
                                </div>
                                <div className="tx-detail">
                                    <span className="tx-label">Units:</span>
                                    <span className="tx-value">
                                        {tx.validation_units_before} → {tx.validation_units_after}
                                    </span>
                                </div>
                            </div>

                            <div className="tx-narration text-muted">{tx.narration}</div>
                        </div>
                    ))}
                </div>
            )}
        </GlassCard>
    );
};

export default TransactionHistory;
