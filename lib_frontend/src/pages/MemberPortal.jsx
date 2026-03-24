import { useEffect, useState } from 'react';
import { useParams, Link } from 'react-router-dom';
import { ArrowLeft, BookOpen, DollarSign, ClipboardList, X, AlertCircle, CheckCircle } from 'lucide-react';
import { getMemberById, getMemberStats, getLoans, getBooks, createLoan, returnLoan } from '../api';
import { StatCard } from '../components/StatCard';
import { toast } from '../components/Toast';

function fmtDate(d) {
    if (!d) return '—';
    const s = String(d);
    const [y, m, day] = s.split('-');
    return `${day}-${m}-${y}`;
}

const STATUS_BADGE = {
    active: 'badge badge-active',
    overdue: 'badge badge-overdue',
    returned: 'badge badge-returned',
};

export default function MemberPortal() {
    const { id } = useParams();
    const [member, setMember] = useState(null);
    const [stats, setStats] = useState(null);
    const [loans, setLoans] = useState([]);
    const [loading, setLoading] = useState(true);
    const [showBorrow, setShowBorrow] = useState(false);
    const [books, setBooks] = useState([]);
    const [selectedBook, setSelectedBook] = useState('');
    const [borrowing, setBorrowing] = useState(false);
    const [borrowError, setBorrowError] = useState('');
    const [returning, setReturning] = useState(null);

    const fetchAll = async () => {
        setLoading(true);
        try {
            const [mRes, sRes, lRes] = await Promise.all([
                getMemberById(id),
                getMemberStats(id),
                getLoans({ member_id: id }),
            ]);
            setMember(mRes.data);
            setStats(sRes.data);
            setLoans(lRes.data);
        } catch {
            toast('Failed to load member data.', 'error');
        } finally {
            setLoading(false);
        }
    };

    useEffect(() => { fetchAll(); }, [id]);

    const openBorrow = async () => {
        setBorrowError('');
        setSelectedBook('');
        setShowBorrow(true);
        try {
            const res = await getBooks();
            setBooks(res.data.filter((b) => b.available_copies > 0));
        } catch {
            toast('Failed to load books.', 'error');
        }
    };

    const handleBorrow = async (e) => {
        e.preventDefault();
        if (!selectedBook) return;
        setBorrowError('');
        setBorrowing(true);
        try {
            await createLoan({ book_id: Number(selectedBook), member_id: Number(id) });
            toast('Book borrowed successfully!', 'success');
            setShowBorrow(false);
            fetchAll();
        } catch (err) {
            const status = err?.response?.status;
            const detail = err?.response?.data?.detail || 'Failed to borrow book.';
            const msg = status === 409
                ? 'You already have an active loan for this book.'
                : status === 400
                    ? `Bad request: ${detail}`
                    : detail;
            setBorrowError(msg);
            toast(msg, 'error');
        } finally {
            setBorrowing(false);
        }
    };

    const handleReturn = async (loanId) => {
        setReturning(loanId);
        try {
            await returnLoan(loanId);
            toast('Book returned!', 'success');
            fetchAll();
        } catch (err) {
            toast(err?.response?.data?.detail || 'Failed to return.', 'error');
        } finally {
            setReturning(null);
        }
    };

    if (loading) return <div className="loading-page"><span className="spinner" /><span>Loading member portal…</span></div>;

    const initials = member?.name?.split(' ').map((w) => w[0]).join('').slice(0, 2).toUpperCase() || '??';

    return (
        <>
            <div className="page-header">
                <Link to="/members" className="back-link">
                    <ArrowLeft size={15} /> Back to Members
                </Link>
                <div className="flex items-center gap-3">
                    <div className="avatar" style={{ width: 52, height: 52, fontSize: 20 }}>{initials}</div>
                    <div>
                        <h2>{member?.name}</h2>
                        <p>{member?.email} · Member ID #{member?.id}</p>
                    </div>
                </div>
            </div>

            <div className="page-body">
                {/* Stats */}
                <div className="section-title mb-4">
                    <ClipboardList size={16} style={{ color: '#6366f1' }} /> Member Statistics
                </div>
                <div className="grid-cols-3 mb-6">
                    <StatCard icon={<BookOpen size={20} />} label="Active Loans" value={stats?.active_loans ?? 0} color="#6366f1" />
                    <StatCard icon={<AlertCircle size={20} />} label="Overdue Loans" value={stats?.overdue_loans ?? 0} color="#ef4444" />
                    <StatCard icon={<DollarSign size={20} />} label="Total Fines Owed"
                        value={stats?.total_fines_owed != null ? `₹${stats.total_fines_owed}` : '₹0'} color="#f97316" />
                </div>

                {/* Loans table */}
                <div className="flex items-center justify-between mb-4">
                    <div className="section-title" style={{ margin: 0 }}>
                        <ClipboardList size={16} style={{ color: '#6366f1' }} /> Loan History
                    </div>
                    <button id="btn-borrow-book" className="btn btn-primary btn-sm" onClick={openBorrow}>
                        <BookOpen size={14} /> Borrow a Book
                    </button>
                </div>

                <div className="table-wrap">
                    <table>
                        <thead>
                            <tr>
                                <th>Loan ID</th>
                                <th>Book ID</th>
                                <th>Due Date</th>
                                <th>Status</th>
                                <th>Days Overdue</th>
                                <th>Fine Owed</th>
                                <th>Returned</th>
                                <th>Action</th>
                            </tr>
                        </thead>
                        <tbody>
                            {loans.length === 0 ? (
                                <tr>
                                    <td colSpan={8} style={{ textAlign: 'center', padding: '40px', color: 'var(--color-muted)' }}>
                                        No loans yet.
                                    </td>
                                </tr>
                            ) : (
                                loans.map((loan) => (
                                    <tr key={loan.id}>
                                        <td style={{ fontWeight: 600 }}>#{loan.id}</td>
                                        <td>{loan.book_id}</td>
                                        <td>{fmtDate(loan.due_date)}</td>
                                        <td>
                                            <span className={STATUS_BADGE[loan.status] || 'badge badge-returned'}>
                                                {loan.status}
                                            </span>
                                        </td>
                                        <td>
                                            {loan.days_overdue > 0
                                                ? <span style={{ color: '#f87171', fontWeight: 700 }}>{loan.days_overdue}d</span>
                                                : <span className="text-muted">—</span>}
                                        </td>
                                        <td>
                                            {loan.fine_owed > 0
                                                ? <span style={{ color: '#fb923c', fontWeight: 700 }}>₹{loan.fine_owed}</span>
                                                : <span className="text-muted">—</span>}
                                        </td>
                                        <td>{fmtDate(loan.returned_date)}</td>
                                        <td>
                                            {loan.status !== 'returned' ? (
                                                <button
                                                    id={`portal-return-${loan.id}`}
                                                    className="btn btn-success btn-sm"
                                                    onClick={() => handleReturn(loan.id)}
                                                    disabled={returning === loan.id}
                                                >
                                                    {returning === loan.id
                                                        ? <span className="spinner" style={{ width: 13, height: 13 }} />
                                                        : <CheckCircle size={13} />}
                                                    Return
                                                </button>
                                            ) : (
                                                <span className="text-muted text-xs">Done</span>
                                            )}
                                        </td>
                                    </tr>
                                ))
                            )}
                        </tbody>
                    </table>
                </div>
            </div>

            {/* Borrow modal */}
            {showBorrow && (
                <div className="modal-overlay" onClick={(e) => e.target === e.currentTarget && setShowBorrow(false)}>
                    <div className="modal">
                        <div className="modal-header">
                            <span className="modal-title">Borrow a Book</span>
                            <button className="modal-close" onClick={() => setShowBorrow(false)}><X size={20} /></button>
                        </div>
                        {borrowError && <div className="error-box"><X size={15} />{borrowError}</div>}
                        <form onSubmit={handleBorrow}>
                            <div className="form-group">
                                <label className="form-label">Select Book (available only)</label>
                                <select
                                    id="borrow-book-select"
                                    className="form-input"
                                    value={selectedBook}
                                    onChange={(e) => setSelectedBook(e.target.value)}
                                    required
                                >
                                    <option value="" style={{ background: '#1e1e35' }}>— Choose a book —</option>
                                    {books.map((b) => (
                                        <option key={b.id} value={b.id} style={{ background: '#1e1e35' }}>
                                            {b.title} by {b.author} · {b.available_copies} available · ISBN: {b.isbn}
                                        </option>
                                    ))}
                                </select>
                                {books.length === 0 && (
                                    <p style={{ color: 'var(--color-muted)', fontSize: 13, marginTop: 6 }}>
                                        No books with available copies right now.
                                    </p>
                                )}
                            </div>
                            <div className="modal-footer">
                                <button type="button" className="btn btn-ghost" onClick={() => setShowBorrow(false)}>Cancel</button>
                                <button
                                    id="btn-confirm-borrow"
                                    type="submit"
                                    className="btn btn-primary"
                                    disabled={borrowing || !selectedBook}
                                >
                                    {borrowing ? <><span className="spinner" style={{ width: 14, height: 14 }} /> Borrowing…</> : 'Confirm Borrow'}
                                </button>
                            </div>
                        </form>
                    </div>
                </div>
            )}
        </>
    );
}
