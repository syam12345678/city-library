import { useEffect, useState } from 'react';
import { AlertTriangle, DollarSign, Clock, RefreshCw, Activity } from 'lucide-react';
import { getLibrarianStats, refreshLoanStatuses } from '../api';
import { StatCard } from '../components/StatCard';
import { toast } from '../components/Toast';

export default function Dashboard() {
    const [stats, setStats] = useState(null);
    const [loading, setLoading] = useState(true);
    const [refreshing, setRefreshing] = useState(false);

    const fetchStats = async () => {
        try {
            const res = await getLibrarianStats();
            setStats(res.data);
        } catch {
            toast('Failed to load librarian stats.', 'error');
        } finally {
            setLoading(false);
        }
    };

    useEffect(() => { fetchStats(); }, []);

    const handleRefresh = async () => {
        setRefreshing(true);
        try {
            const res = await refreshLoanStatuses();
            toast(res.data?.message || 'Loan statuses refreshed successfully.', 'success');
            fetchStats();
        } catch {
            toast('Refresh failed.', 'error');
        } finally {
            setRefreshing(false);
        }
    };

    return (
        <>
            <div className="page-header">
                <div className="toolbar">
                    <div>
                        <h2>Librarian Dashboard</h2>
                        <p>Overview of library activity and outstanding metrics</p>
                    </div>
                </div>
            </div>

            <div className="page-body">
                {loading ? (
                    <div className="loading-page">
                        <span className="spinner" />
                        <span>Loading statistics…</span>
                    </div>
                ) : (
                    <>
                        <div className="section-title" style={{ marginTop: 4 }}>
                            <Activity size={14} style={{ color: 'var(--accent)' }} />
                            Library Statistics
                        </div>

                        <div className="grid-cols-3 mb-6">
                            <StatCard
                                icon={<AlertTriangle size={20} />}
                                label="Overdue Loans"
                                value={stats?.overdue_loans ?? 0}
                                color="#dc2626"
                                bgColor="#fef2f2"
                            />
                            <StatCard
                                icon={<DollarSign size={20} />}
                                label="Total Fines Owed"
                                value={stats?.total_fines_amount != null ? `₹${stats.total_fines_amount}` : '₹0'}
                                color="#b45309"
                                bgColor="#fffbeb"
                            />
                            <StatCard
                                icon={<Clock size={20} />}
                                label="Max Days Overdue"
                                value={stats?.max_days_overdue ?? 0}
                                color="#1a56db"
                                bgColor="#eff6ff"
                            />
                        </div>

                        <div className="section-title">
                            <RefreshCw size={14} style={{ color: 'var(--accent)' }} />
                            Quick Actions
                        </div>

                        <div className="card">
                            <div className="quick-actions">
                                <div className="quick-action-item">
                                    <div>
                                        <div style={{ fontWeight: 600, fontSize: 14, color: 'var(--text-primary)' }}>
                                            Refresh Loan Statuses
                                        </div>
                                        <div className="text-muted text-sm" style={{ marginTop: 4 }}>
                                            Recalculate overdue flags and fines for all active loans in the system
                                        </div>
                                    </div>
                                    <button
                                        id="btn-refresh-statuses"
                                        className="btn btn-primary"
                                        onClick={handleRefresh}
                                        disabled={refreshing}
                                    >
                                        {refreshing
                                            ? <><span className="spinner" style={{ width: 14, height: 14 }} /> Refreshing…</>
                                            : <><RefreshCw size={14} /> Refresh Now</>
                                        }
                                    </button>
                                </div>
                            </div>
                        </div>
                    </>
                )}
            </div>
        </>
    );
}
