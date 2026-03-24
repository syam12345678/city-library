import axios from 'axios';

const api = axios.create({
    baseURL: 'http://localhost:8000/api/v1',
    headers: { 'Content-Type': 'application/json' },
});

// ── Books ─────────────────────────────────────────────
export const getBooks = (params = {}) => api.get('/books', { params });
export const getBookById = (id) => api.get(`/books/${id}`);
export const createBook = (data) => api.post('/books', data);
export const updateBook = (id, data) => api.put(`/books/${id}`, data);
export const deleteBook = (id) => api.delete(`/books/${id}`);

// ── Members ───────────────────────────────────────────
export const getMembers = () => api.get('/members');
export const getMemberById = (id) => api.get(`/members/${id}`);
export const createMember = (data) => api.post('/members', data);

// ── Loans ─────────────────────────────────────────────
export const getLoans = (params = {}) => api.get('/loans', { params });
export const getLoanById = (id) => api.get(`/loans/${id}`);
export const createLoan = (data) => api.post('/loans', data);
export const returnLoan = (id) => api.patch(`/loans/${id}/return`);
export const refreshLoanStatuses = () => api.post('/loans/refresh-statuses');

// ── Stats ─────────────────────────────────────────────
export const getLibrarianStats = () => api.get('/stats/librarian');
export const getMemberStats = (id) => api.get(`/stats/member/${id}`);

export default api;
