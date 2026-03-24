export function StatCard({ icon, label, value, color = '#6366f1', bgColor }) {
    return (
        <div className="stat-card">
            <div
                className="icon-wrap"
                style={{ background: bgColor || `${color}22` }}
            >
                <span style={{ color }}>{icon}</span>
            </div>
            <div>
                <div className="value">{value ?? '—'}</div>
                <div className="label">{label}</div>
            </div>
        </div>
    );
}
