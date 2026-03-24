import { useState, useCallback } from 'react';
import { CheckCircle, XCircle, Info, X } from 'lucide-react';

// ── Toast Context ─────────────────────────────────────────
let _addToast = null;

export function toast(message, type = 'info') {
    if (_addToast) _addToast(message, type);
}

export function ToastContainer() {
    const [toasts, setToasts] = useState([]);

    const add = useCallback((message, type = 'info') => {
        const id = Date.now();
        setToasts((t) => [...t, { id, message, type }]);
        setTimeout(() => setToasts((t) => t.filter((x) => x.id !== id)), 4000);
    }, []);

    _addToast = add;

    const icons = {
        success: <CheckCircle size={16} />,
        error: <XCircle size={16} />,
        info: <Info size={16} />,
    };

    return (
        <div className="toast-container">
            {toasts.map((t) => (
                <div key={t.id} className={`toast toast-${t.type}`}>
                    {icons[t.type]}
                    <span style={{ flex: 1 }}>{t.message}</span>
                    <button
                        onClick={() => setToasts((x) => x.filter((i) => i.id !== t.id))}
                        style={{ background: 'none', border: 'none', cursor: 'pointer', color: 'inherit', padding: '0 0 0 4px' }}
                    >
                        <X size={14} />
                    </button>
                </div>
            ))}
        </div>
    );
}
