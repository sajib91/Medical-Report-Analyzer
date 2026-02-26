import { create } from 'zustand'

export const useStore = create((set) => ({
  user: null,
  isAuthenticated: false,
  isLoading: false,

  setUser: (user) => set({ user, isAuthenticated: !!user }),
  clearUser: () => set({ user: null, isAuthenticated: false }),
  setLoading: (isLoading) => set({ isLoading }),
}))

export const useReportStore = create((set) => ({
  reports: [],
  currentReport: null,
  isLoading: false,

  setReports: (reports) => set({ reports }),
  setCurrentReport: (report) => set({ currentReport: report }),
  addReport: (report) => set((state) => ({
    reports: [report, ...state.reports],
  })),
  removeReport: (reportId) => set((state) => ({
    reports: state.reports.filter((r) => r.id !== reportId),
  })),
  setLoading: (isLoading) => set({ isLoading }),
}))
