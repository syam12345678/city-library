import { useEffect, useState } from 'react';
import { Plus, BookOpen, X } from 'lucide-react';
import { getBooks, createBook } from '../api';
import { BookTable } from '../components/BookTable';
import { SearchBar } from '../components/SearchBar';
import { toast } from '../components/Toast';

const EMPTY_FORM = { title: '', author: '', genre: 'Fiction', isbn: '', total_copies: 1 };
const GENRES = ['Fiction', 'Non-Fiction', 'Fantasy', 'Sci-Fi', 'Memoir'];

export default function Books() {
    const [books, setBooks] = useState([]);
    const [loading, setLoading] = useState(true);
    const [query, setQuery] = useState('');
    const [genre, setGenre] = useState('');
    const [showModal, setShowModal] = useState(false);
    const [form, setForm] = useState(EMPTY_FORM);
    const [saving, setSaving] = useState(false);
    const [formError, setFormError] = useState('');

    const fetchBooks = async () => {
        setLoading(true);
        try {
            const params = {};
            if (query) params.title = query;
            if (genre) params.genre = genre;
            const res = await getBooks(params);
            setBooks(res.data);
        } catch {
            toast('Failed to load books.', 'error');
        } finally {
            setLoading(false);
        }
    };

    useEffect(() => {
        const t = setTimeout(fetchBooks, 300);
        return () => clearTimeout(t);
    }, [query, genre]);

    const handleSubmit = async (e) => {
        e.preventDefault();
        setFormError('');
        setSaving(true);
        try {
            await createBook({ ...form, total_copies: Number(form.total_copies) });
            toast('Book added successfully!', 'success');
            setShowModal(false);
            setForm(EMPTY_FORM);
            fetchBooks();
        } catch (err) {
            const detail = err?.response?.data?.detail;
            const msg = Array.isArray(detail)
                ? detail.map((d) => d.msg).join(', ')
                : detail || 'Failed to add book.';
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
                        <h2>Book Catalog</h2>
                        <p>Search, filter, and manage all library books</p>
                    </div>
                    <button id="btn-add-book" className="btn btn-primary" onClick={() => { setShowModal(true); setFormError(''); }}>
                        <Plus size={16} /> Add New Book
                    </button>
                </div>
            </div>

            <div className="page-body">
                <SearchBar
                    query={query}
                    onQuery={setQuery}
                    genre={genre}
                    onGenre={setGenre}
                    placeholder="Search by title…"
                    showGenre
                />

                {loading ? (
                    <div className="loading-page"><span className="spinner" /><span>Loading books…</span></div>
                ) : (
                    <>
                        <div style={{ marginBottom: 12, color: 'var(--color-muted)', fontSize: 13 }}>
                            <BookOpen size={14} style={{ display: 'inline', marginRight: 6 }} />
                            {books.length} book{books.length !== 1 ? 's' : ''} found
                        </div>
                        <BookTable books={books} />
                    </>
                )}
            </div>

            {showModal && (
                <div className="modal-overlay" onClick={(e) => e.target === e.currentTarget && setShowModal(false)}>
                    <div className="modal">
                        <div className="modal-header">
                            <span className="modal-title">Add New Book</span>
                            <button className="modal-close" onClick={() => setShowModal(false)}><X size={20} /></button>
                        </div>

                        {formError && (
                            <div className="error-box">
                                <X size={15} />{formError}
                            </div>
                        )}

                        <form onSubmit={handleSubmit}>
                            <div className="form-group">
                                <label className="form-label">Title *</label>
                                <input id="field-title" className="form-input" required value={form.title}
                                    onChange={(e) => setForm({ ...form, title: e.target.value })} placeholder="e.g. Dune" />
                            </div>
                            <div className="form-group">
                                <label className="form-label">Author *</label>
                                <input id="field-author" className="form-input" required value={form.author}
                                    onChange={(e) => setForm({ ...form, author: e.target.value })} placeholder="e.g. Frank Herbert" />
                            </div>
                            <div className="form-group">
                                <label className="form-label">Genre *</label>
                                <select id="field-genre" className="form-input" value={form.genre}
                                    onChange={(e) => setForm({ ...form, genre: e.target.value })}>
                                    {GENRES.map((g) => <option key={g} value={g} style={{ background: '#1e1e35' }}>{g}</option>)}
                                </select>
                            </div>
                            <div className="form-group">
                                <label className="form-label">ISBN *</label>
                                <input id="field-isbn" className="form-input" required value={form.isbn}
                                    onChange={(e) => setForm({ ...form, isbn: e.target.value })} placeholder="e.g. 978-0-441-01359-2" />
                            </div>
                            <div className="form-group">
                                <label className="form-label">Total Copies *</label>
                                <input id="field-copies" className="form-input" required type="number" min={1} value={form.total_copies}
                                    onChange={(e) => setForm({ ...form, total_copies: e.target.value })} />
                            </div>

                            <div className="modal-footer">
                                <button type="button" className="btn btn-ghost" onClick={() => setShowModal(false)}>Cancel</button>
                                <button id="btn-save-book" type="submit" className="btn btn-primary" disabled={saving}>
                                    {saving ? <><span className="spinner" style={{ width: 14, height: 14 }} /> Saving…</> : 'Add Book'}
                                </button>
                            </div>
                        </form>
                    </div>
                </div>
            )}
        </>
    );
}
