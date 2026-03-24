import { Search, SlidersHorizontal } from 'lucide-react';

const GENRES = ['', 'Fiction', 'Non-Fiction', 'Fantasy', 'Sci-Fi', 'Memoir'];

export function SearchBar({ query, onQuery, genre, onGenre, placeholder = 'Search…', showGenre = false }) {
    return (
        <div className="search-bar">
            <div className="search-input-wrap">
                <Search size={15} />
                <input
                    id="search-input"
                    className="search-input"
                    type="text"
                    placeholder={placeholder}
                    value={query}
                    onChange={(e) => onQuery(e.target.value)}
                />
            </div>

            {showGenre && (
                <div style={{ display: 'flex', alignItems: 'center', gap: 8 }}>
                    <SlidersHorizontal size={15} style={{ color: 'var(--color-muted)' }} />
                    <select
                        id="genre-filter"
                        className="select-input"
                        value={genre}
                        onChange={(e) => onGenre(e.target.value)}
                    >
                        {GENRES.map((g) => (
                            <option key={g} value={g} style={{ background: '#1e1e35' }}>
                                {g === '' ? 'All Genres' : g}
                            </option>
                        ))}
                    </select>
                </div>
            )}
        </div>
    );
}
