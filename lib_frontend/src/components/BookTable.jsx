import { useState } from 'react';
import { ArrowUpDown } from 'lucide-react';

export function BookTable({ books, onAddBook, extraActions }) {
    const [sortKey, setSortKey] = useState('title');
    const [sortDir, setSortDir] = useState('asc');

    const sort = (key) => {
        if (sortKey === key) setSortDir((d) => (d === 'asc' ? 'desc' : 'asc'));
        else { setSortKey(key); setSortDir('asc'); }
    };

    const sorted = [...books].sort((a, b) => {
        const av = a[sortKey] ?? '';
        const bv = b[sortKey] ?? '';
        const cmp = typeof av === 'string'
            ? av.localeCompare(bv)
            : av - bv;
        return sortDir === 'asc' ? cmp : -cmp;
    });

    const Th = ({ col, label }) => (
        <th onClick={() => sort(col)} title={`Sort by ${label}`}>
            <span style={{ display: 'flex', alignItems: 'center', gap: 4 }}>
                {label}
                <ArrowUpDown size={11} style={{ opacity: sortKey === col ? 1 : 0.3 }} />
            </span>
        </th>
    );

    return (
        <div className="table-wrap">
            <table>
                <thead>
                    <tr>
                        <Th col="title" label="Title" />
                        <Th col="author" label="Author" />
                        <Th col="genre" label="Genre" />
                        <Th col="isbn" label="ISBN" />
                        <Th col="available_copies" label="Available" />
                        <Th col="total_copies" label="Total" />
                        {extraActions && <th>Actions</th>}
                    </tr>
                </thead>
                <tbody>
                    {sorted.length === 0 ? (
                        <tr>
                            <td colSpan={7} style={{ textAlign: 'center', padding: '40px', color: 'var(--color-muted)' }}>
                                No books found.
                            </td>
                        </tr>
                    ) : (
                        sorted.map((book) => (
                            <tr key={book.id}>
                                <td style={{ fontWeight: 600, maxWidth: 220 }} className="truncate">{book.title}</td>
                                <td className="text-muted">{book.author}</td>
                                <td><span className="badge-genre">{book.genre}</span></td>
                                <td style={{ fontFamily: 'monospace', fontSize: 12, color: 'var(--color-muted)' }}>{book.isbn}</td>
                                <td>
                                    <div className="copies-bar">
                                        <span className={`dot ${book.available_copies > 0 ? 'dot-green' : 'dot-red'}`} />
                                        <span className="fraction">{book.available_copies}</span>
                                    </div>
                                </td>
                                <td className="text-muted">{book.total_copies}</td>
                                {extraActions && <td>{extraActions(book)}</td>}
                            </tr>
                        ))
                    )}
                </tbody>
            </table>
        </div>
    );
}
