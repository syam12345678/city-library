import { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { Users, ChevronRight, Search, Plus, X } from 'lucide-react';
import { getMembers, createMember } from '../api';
import { toast } from '../components/Toast';

export default function Members() {
    const [members, setMembers] = useState([]);
    const [loading, setLoading] = useState(true);
    const [query, setQuery] = useState('');
    const [showModal, setShowModal] = useState(false);
    const [form, setForm] = useState({ name: '', email: '' });
    const [saving, setSaving] = useState(false);
    const [formError, setFormError] = useState('');

    const fetchMembers = async () => {
        try {
            const res = await getMembers();
            setMembers(res.data);
        } catch {
            toast('Failed to load members.', 'error');
        } finally {
            setLoading(false);
        }
    };

    useEffect(() => { fetchMembers(); }, []);

    const filtered = members.filter((m) =>
        m.name.toLowerCase().includes(query.toLowerCase()) ||
        m.email.toLowerCase().includes(query.toLowerCase())
    );

    const saveInitials = (name) => name.split(' ').map((w) => w[0]).join('').slice(0, 2).toUpperCase();

    const handleCreate = async (e) => {
        e.preventDefault();
        setFormError('');
        setSaving(true);
        try {
            await createMember(form);
            toast('Member created!', 'success');
            setShowModal(false);
            setForm({ name: '', email: '' });
            fetchMembers();
        } catch (err) {
            const detail = err?.response?.data?.detail;
            const msg = Array.isArray(detail)
                ? detail.map((d) => d.msg).join(', ')
                : detail || 'Failed to create member.';
            setFormError(msg);
            toast(msg, 'error');
        } finally {
            setSaving(false);
        }
    };

    return (
        <>
            <div className="page-header">
                <div className="flex items-center justify-between">
                    <div>
                        <h2>Member List</h2>
                        <p>All registered library members</p>
                    </div>
                    <button id="btn-add-member" className="btn btn-primary" onClick={() => { setShowModal(true); setFormError(''); }}>
                        <Plus size={16} /> Add Member
                    </button>
                </div>
            </div>

            <div className="page-body">
                {/* Search */}
                <div className="search-bar mb-5">
                    <div className="search-input-wrap">
                        <Search size={15} />
                        <input
                            id="member-search"
                            className="search-input"
                            placeholder="Search by name or email…"
                            value={query}
                            onChange={(e) => setQuery(e.target.value)}
                        />
                    </div>
                    <span style={{ color: 'var(--color-muted)', fontSize: 13 }}>
                        <Users size={14} style={{ display: 'inline', marginRight: 5 }} />
                        {filtered.length} member{filtered.length !== 1 ? 's' : ''}
                    </span>
                </div>

                {loading ? (
                    <div className="loading-page"><span className="spinner" /><span>Loading members…</span></div>
                ) : (
                    <div style={{ display: 'flex', flexDirection: 'column', gap: 10 }}>
                        {filtered.length === 0 ? (
                            <div className="empty-state">
                                <Users size={48} />
                                <p style={{ fontWeight: 600 }}>No members found</p>
                            </div>
                        ) : (
                            filtered.map((m) => (
                                <div key={m.id} className="member-card">
                                    <div className="flex items-center gap-3">
                                        <div className="avatar">{saveInitials(m.name)}</div>
                                        <div>
                                            <div style={{ fontWeight: 600 }}>{m.name}</div>
                                            <div className="text-sm text-muted">{m.email}</div>
                                        </div>
                                    </div>
                                    <div className="flex items-center gap-3">
                                        <span style={{ fontSize: 11, color: 'var(--color-muted)' }}>ID #{m.id}</span>
                                        <Link
                                            to={`/members/${m.id}`}
                                            id={`view-member-${m.id}`}
                                            className="btn btn-secondary btn-sm"
                                        >
                                            View Portal <ChevronRight size={13} />
                                        </Link>
                                    </div>
                                </div>
                            ))
                        )}
                    </div>
                )}
            </div>

            {showModal && (
                <div className="modal-overlay" onClick={(e) => e.target === e.currentTarget && setShowModal(false)}>
                    <div className="modal">
                        <div className="modal-header">
                            <span className="modal-title">Add New Member</span>
                            <button className="modal-close" onClick={() => setShowModal(false)}><X size={20} /></button>
                        </div>
                        {formError && <div className="error-box"><X size={15} />{formError}</div>}
                        <form onSubmit={handleCreate}>
                            <div className="form-group">
                                <label className="form-label">Full Name *</label>
                                <input id="field-member-name" className="form-input" required value={form.name}
                                    onChange={(e) => setForm({ ...form, name: e.target.value })} placeholder="e.g. John Smith" />
                            </div>
                            <div className="form-group">
                                <label className="form-label">Email * (must end with @email.com)</label>
                                <input id="field-member-email" className="form-input" required type="email" value={form.email}
                                    onChange={(e) => setForm({ ...form, email: e.target.value })} placeholder="john@email.com" />
                            </div>
                            <div className="modal-footer">
                                <button type="button" className="btn btn-ghost" onClick={() => setShowModal(false)}>Cancel</button>
                                <button id="btn-save-member" type="submit" className="btn btn-primary" disabled={saving}>
                                    {saving ? <><span className="spinner" style={{ width: 14, height: 14 }} /> Saving…</> : 'Create Member'}
                                </button>
                            </div>
                        </form>
                    </div>
                </div>
            )}
        </>
    );
}
