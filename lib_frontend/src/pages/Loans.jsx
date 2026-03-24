import { useEffect, useState } from 'react';
import { ClipboardList, Filter } from 'lucide-react';
import { getLoans } from '../api';
import { LoanRow } from '../components/LoanRow';
import { toast } from '../components/Toast';

const STATUS_OPTIONS = ['', 'active', 'overdue', 'returned'];

export default function Loans() {
    const [loans, setLoans] = useState([]);
    const [loading, setLoading] = useState(true);
    const [status, setStatus] = useState('');
    const [memberFilter, setMemberFilter] = useState('');

    const fetchLoans = async () => {
        setLoading(true);
        try {
            const params = {};
            if (status) params.status = status;
            if (memberFilter) params.member_id = memberFilter;
            const res = await getLoans(params);
            setLoans(res.data);
        } catch {
            toast('Failed to load loans.', 'error');
        } finally {
            setLoading(false);
        }
    };

    useEffect(() => { fetchLoans(); }, [status, memberFilter]);

    const counts = loans.reduce((acc, l) => {
        acc[l.status] = (acc[l.status] || 0) + 1;
        return acc;
    }, {});

    return (
        <>
            <div className="page-header">
                <h2>Loan Management</h2>
                <p>View all loans, track overdue items, and process returns</p>
            </div>

            <div className="page-body">
                {/* Summary pills */}
                <div className="flex gap-3 mb-5" style={{ flexWrap: 'wrap' }}>
                    {[
                        { s: 'active', label: 'Active', cls: 'badge-active' },
                        { s: 'overdue', label: 'Overdue', cls: 'badge-overdue' },
                        { s: 'returned', label: 'Returned', cls: 'badge-returned' },
                    ].map(({ s, label, cls }) => (
                        <button
                            key={s}
                            id={`filter-${s}`}
                            className={`badge ${cls}`}
                            style={{ cursor: 'pointer', border: 'none', padding: '6px 14px', fontSize: 12 }}
                            onClick={() => setStatus((prev) => (prev === s ? '' : s))}
                        >
                            {label}: {counts[s] || 0}
                        </button>
                    ))}
                </div>

                {/* Filters */}
                <div className="search-bar mb-5">
                    <div style={{ display: 'flex', alignItems: 'center', gap: 8 }}>
                        <Filter size={15} style={{ color: 'var(--color-muted)' }} />
                        <select
                            id="status-filter"
                            className="select-input"
                            value={status}
                            onChange={(e) => setStatus(e.target.value)}
                        >
                            {STATUS_OPTIONS.map((s) => (
                                <option key={s} value={s} style={{ background: '#1e1e35' }}>
                                    {s === '' ? 'All Statuses' : s.charAt(0).toUpperCase() + s.slice(1)}
                                </option>
                            ))}
                        </select>
                    </div>

                    <div className="search-input-wrap" style={{ maxWidth: 200 }}>
                        <input
                            id="member-id-filter"
                            className="search-input"
                            type="number"
                            placeholder="Filter by Member ID…"
                            value={memberFilter}
                            onChange={(e) => setMemberFilter(e.target.value)}
                            style={{ paddingLeft: 12 }}
                        />
                    </div>

                    <span style={{ color: 'var(--color-muted)', fontSize: 13 }}>
                        <ClipboardList size={14} style={{ display: 'inline', marginRight: 5 }} />
                        {loans.length} loan{loans.length !== 1 ? 's' : ''}
                    </span>
                </div>

                {loading ? (
                    <div className="loading-page"><span className="spinner" /><span>Loading loans…</span></div>
                ) : (
                    <div className="table-wrap">
                        <table>
                            <thead>
                                <tr>
                                    <th>ID</th>
                                    <th>Book ID</th>
                                    <th>Member ID</th>
                                    <th>Due Date</th>
                                    <th>Status</th>
                                    <th>Days Overdue</th>
                                    <th>Fine Owed</th>
                                    <th>Returned On</th>
                                    <th>Action</th>
                                </tr>
                            </thead>
                            <tbody>
                                {loans.length === 0 ? (
                                    <tr>
                                        <td colSpan={9} style={{ textAlign: 'center', padding: '40px', color: 'var(--color-muted)' }}>
                                            No loans match your filters.
                                        </td>
                                    </tr>
                                ) : (
                                    loans.map((loan) => (
                                        <LoanRow key={loan.id} loan={loan} onRefresh={fetchLoans} />
                                    ))
                                )}
                            </tbody>
                        </table>
                    </div>
                )}
            </div>
        </>
    );
}
