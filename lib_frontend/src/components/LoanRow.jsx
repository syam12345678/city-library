import { useState } from 'react';
import { returnLoan } from '../api';
import { toast } from './Toast';
import { RotateCcw, AlertCircle } from 'lucide-react';

function fmtDate(d) {
    if (!d) return '—';
    const [y, m, day] = d.split('-');
    return `${day}-${m}-${y}`;
}

const STATUS_BADGE = {
    active: 'badge badge-active',
    overdue: 'badge badge-overdue',
    returned: 'badge badge-returned',
};

export function LoanRow({ loan, onRefresh }) {
    const [loading, setLoading] = useState(false);

    const handleReturn = async () => {
        setLoading(true);
        try {
            await returnLoan(loan.id);
            toast('Book returned successfully!', 'success');
            onRefresh();
        } catch (err) {
            const msg = err?.response?.data?.detail || 'Failed to return book.';
            toast(msg, 'error');
        } finally {
            setLoading(false);
        }
    };

    return (
        <tr>
            <td style={{ fontWeight: 600 }}>#{loan.id}</td>
            <td>{loan.book_id}</td>
            <td>{loan.member_id}</td>
            <td>{fmtDate(String(loan.due_date))}</td>
            <td>
                <span className={STATUS_BADGE[loan.status] || 'badge badge-returned'}>
                    {loan.status === 'overdue' && <AlertCircle size={11} />}
                    {loan.status}
                </span>
            </td>
            <td>
                {loan.days_overdue > 0 ? (
                    <span style={{ color: '#f87171', fontWeight: 700 }}>{loan.days_overdue}d</span>
                ) : (
                    <span className="text-muted">—</span>
                )}
            </td>
            <td>
                {loan.fine_owed > 0 ? (
                    <span style={{ color: '#fb923c', fontWeight: 700 }}>₹{loan.fine_owed}</span>
                ) : (
                    <span className="text-muted">—</span>
                )}
            </td>
            <td>{fmtDate(loan.returned_date ? String(loan.returned_date) : null)}</td>
            <td>
                {loan.status !== 'returned' ? (
                    <button
                        id={`return-loan-${loan.id}`}
                        className="btn btn-success btn-sm"
                        onClick={handleReturn}
                        disabled={loading}
                    >
                        {loading ? <span className="spinner" style={{ width: 14, height: 14 }} /> : <RotateCcw size={13} />}
                        Return
                    </button>
                ) : (
                    <span className="text-muted text-xs">Returned</span>
                )}
            </td>
        </tr>
    );
}
