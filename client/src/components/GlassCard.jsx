/**
 * Reusable Glass Card Component
 */
import React from 'react';
import '../styles/global.css';

const GlassCard = ({ children, className = '', style = {}, onClick }) => {
    return (
        <div
            className={`glass-card ${className}`}
            style={style}
            onClick={onClick}
        >
            {children}
        </div>
    );
};

export default GlassCard;
