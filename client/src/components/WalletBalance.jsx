/**
 * Wallet Balance Component
 */
import React, { useState, useEffect } from 'react';
import { walletAPI } from '../services/api';
import { useAuth } from '../context/AuthContext';
import GlassCard from './GlassCard';
import './WalletBalance.css';

const WalletBalance = () => {
    const { user } = useAuth();
    const [balance, setBalance] = useState(null);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState('');

    useEffect(() => {
        fetchBalance();
    }, []);

    const fetchBalance = async () => {
        try {
            setLoading(true);
            setError('');
            const response = await walletAPI.getBalance(user.username);
            if (response.status === '00' && response.data && response.data.length > 0) {
                setBalance(response.data[0].validation_units);
            }
        } catch (err) {
            setError('Failed to load wallet balance');
        } finally {
            setLoading(false);
        }
    };

    return (
        <GlassCard className="wallet-balance">
            <div className="wallet-header">
                <h3>Wallet Balance</h3>
                <button className="btn-refresh" onClick={fetchBalance} disabled={loading}>
                    🔄
                </button>
            </div>

            {loading ? (
                <div className="wallet-loading">
                    <div className="spinner"></div>
                </div>
            ) : error ? (
                <div className="wallet-error text-error">{error}</div>
            ) : (
                <div className="wallet-content">
                    <div className="balance-amount gradient-text">
                        {balance !== null ? balance : '--'}
                    </div>
                    <div className="balance-label text-muted">Validation Units</div>
                </div>
            )}
        </GlassCard>
    );
};

export default WalletBalance;
