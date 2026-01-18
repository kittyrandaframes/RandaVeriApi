/**
 * NIN Validation Card Component
 */
import React, { useState } from 'react';
import { ninAPI } from '../services/api';
import { useAuth } from '../context/AuthContext';
import GlassCard from './GlassCard';
import './NINValidationCard.css';

const NINValidationCard = ({ onValidationComplete }) => {
    const { user } = useAuth();
    const [nin, setNin] = useState('');
    const [loading, setLoading] = useState(false);
    const [result, setResult] = useState(null);
    const [error, setError] = useState('');

    const handleVerify = async (e) => {
        e.preventDefault();

        if (!nin || nin.length !== 11) {
            setError('Please enter a valid 11-digit NIN');
            return;
        }

        try {
            setLoading(true);
            setError('');
            setResult(null);

            const response = await ninAPI.verifyNIN(user.username, nin);

            if (response.status === 200) {
                setResult(response.data);
                if (onValidationComplete) {
                    onValidationComplete();
                }
            } else {
                setError(response.message || 'Verification failed');
            }
        } catch (err) {
            setError(err.response?.data?.detail || 'Verification failed. Please try again.');
        } finally {
            setLoading(false);
        }
    };

    const handleReset = () => {
        setNin('');
        setResult(null);
        setError('');
    };

    return (
        <GlassCard className="nin-validation-card">
            <h3 className="card-title">NIN Validation</h3>

            {!result ? (
                <form onSubmit={handleVerify}>
                    <div className="form-group">
                        <label className="form-label">National Identity Number</label>
                        <input
                            type="text"
                            className="input"
                            placeholder="Enter 11-digit NIN"
                            value={nin}
                            onChange={(e) => setNin(e.target.value.replace(/\D/g, '').slice(0, 11))}
                            maxLength="11"
                            disabled={loading}
                        />
                        <div className="hint text-muted mt-1">
                            Test NINs: 98765432109, 09876543210, 45612378903
                        </div>
                    </div>

                    {error && <div className="error-message text-error mb-2">{error}</div>}

                    <button type="submit" className="btn btn-primary" disabled={loading}>
                        {loading ? (
                            <>
                                <span className="spinner-small"></span>
                                Verifying...
                            </>
                        ) : (
                            'Verify NIN'
                        )}
                    </button>
                </form>
            ) : (
                <div className="nin-result fade-in">
                    <div className="result-header">
                        <div className="success-badge">✓ Verification Successful</div>
                        <button className="btn btn-secondary btn-sm" onClick={handleReset}>
                            New Verification
                        </button>
                    </div>

                    <div className="result-content">
                        {result.image && (
                            <div className="result-image">
                                <img src={`data:image/jpeg;base64,${result.image}`} alt="Profile" />
                            </div>
                        )}

                        <div className="result-grid">
                            <div className="result-item">
                                <div className="result-label">Full Name</div>
                                <div className="result-value">
                                    {result.fname} {result.mname} {result.lname}
                                </div>
                            </div>

                            <div className="result-item">
                                <div className="result-label">Date of Birth</div>
                                <div className="result-value">{result.dob}</div>
                            </div>

                            <div className="result-item">
                                <div className="result-label">Phone</div>
                                <div className="result-value">{result.phone}</div>
                            </div>

                            <div className="result-item">
                                <div className="result-label">State of Origin</div>
                                <div className="result-value">{result.stateOfOrigin}</div>
                            </div>

                            <div className="result-item">
                                <div className="result-label">LGA of Origin</div>
                                <div className="result-value">{result.lgaOfOrigin}</div>
                            </div>

                            <div className="result-item">
                                <div className="result-label">Town</div>
                                <div className="result-value">{result.town}</div>
                            </div>

                            <div className="result-item">
                                <div className="result-label">Residence Address</div>
                                <div className="result-value">{result.residenceAdress}</div>
                            </div>

                            <div className="result-item">
                                <div className="result-label">Residence State</div>
                                <div className="result-value">{result.residenceState}</div>
                            </div>

                            <div className="result-item">
                                <div className="result-label">Residence LGA</div>
                                <div className="result-value">{result.residenceLga}</div>
                            </div>

                            <div className="result-item">
                                <div className="result-label">Residence Town</div>
                                <div className="result-value">{result.residenceTown}</div>
                            </div>

                            <div className="result-item">
                                <div className="result-label">Transaction ID</div>
                                <div className="result-value transaction-id">{result.transaction_id}</div>
                            </div>

                            <div className="result-item">
                                <div className="result-label">Units Used</div>
                                <div className="result-value">
                                    {result.validation_units_before} → {result.validation_units_after}
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            )}
        </GlassCard>
    );
};

export default NINValidationCard;
