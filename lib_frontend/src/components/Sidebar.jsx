import { NavLink } from 'react-router-dom';
import { LayoutDashboard, BookOpen, Users, ClipboardList } from 'lucide-react';

const links = [
    { to: '/', icon: <LayoutDashboard size={16} />, label: 'Dashboard' },
    { to: '/books', icon: <BookOpen size={16} />, label: 'Books' },
    { to: '/members', icon: <Users size={16} />, label: 'Members' },
    { to: '/loans', icon: <ClipboardList size={16} />, label: 'Loans' },
];

export function Sidebar() {
    return (
        <aside className="sidebar">
            <div className="sidebar-logo">
                <h1>📚 City Library</h1>
                <p>Syam</p>
            </div>

            <nav className="sidebar-nav">
                {links.map(({ to, icon, label }) => (
                    <NavLink
                        key={to}
                        to={to}
                        end={to === '/'}
                        className={({ isActive }) => `nav-link${isActive ? ' active' : ''}`}
                        id={`nav-${label.toLowerCase()}`}
                    >
                        {icon}
                        {label}
                    </NavLink>
                ))}
            </nav>

            <div className="sidebar-footer">
                Library v1.0 · API :8000
            </div>
        </aside>
    );
}
