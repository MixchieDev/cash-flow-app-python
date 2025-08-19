import { create } from 'zustand'
import { persist } from 'zustand/middleware'
import { Company, CompanyDetail } from '@/types'

interface CompanyState {
  companies: Company[]
  activeCompany: CompanyDetail | null
  selectedDate: Date
  setCompanies: (companies: Company[]) => void
  setActiveCompany: (company: CompanyDetail | null) => void
  updateCompany: (company: Company) => void
  setSelectedDate: (date: Date) => void
  navigateDate: (days: number) => void
  goToToday: () => void
}

export const useCompanyStore = create<CompanyState>()(
  persist(
    (set, get) => ({
      companies: [],
      activeCompany: null,
      selectedDate: new Date(),

      setCompanies: (companies: Company[]) => {
        set({ companies })
      },

      setActiveCompany: (company: CompanyDetail | null) => {
        set({ activeCompany: company })
      },

      updateCompany: (company: Company) => {
        set((state) => ({
          companies: state.companies.map((c) =>
            c.id === company.id ? company : c
          ),
          activeCompany:
            state.activeCompany?.id === company.id
              ? { ...state.activeCompany, ...company }
              : state.activeCompany,
        }))
      },

      setSelectedDate: (date: Date) => {
        set({ selectedDate: date })
      },

      navigateDate: (days: number) => {
        const { selectedDate } = get()
        const newDate = new Date(selectedDate)
        newDate.setDate(newDate.getDate() + days)
        set({ selectedDate: newDate })
      },

      goToToday: () => {
        set({ selectedDate: new Date() })
      },
    }),
    {
      name: 'company-storage',
      partialize: (state) => ({
        activeCompany: state.activeCompany,
        selectedDate: state.selectedDate,
      }),
    }
  )
)