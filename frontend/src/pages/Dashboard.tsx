import { useCompanyStore } from '@/stores/companyStore'
import { BarChart3, Users, CreditCard, TrendingUp } from 'lucide-react'

export default function Dashboard() {
  const { activeCompany } = useCompanyStore()

  if (!activeCompany) {
    return (
      <div className="text-center py-12">
        <h2 className="text-2xl font-bold text-gray-900">No Company Selected</h2>
        <p className="mt-2 text-gray-600">Please select or create a company to get started.</p>
      </div>
    )
  }

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-gray-900">Dashboard</h1>
        <p className="text-gray-600">Overview of your cash flow and business metrics</p>
      </div>

      {/* Metrics Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        <div className="card">
          <div className="card-content">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm font-medium text-gray-600">Current Balance</p>
                <p className="text-2xl font-bold text-gray-900">
                  {activeCompany.currency_symbol}{activeCompany.current_balance.toLocaleString()}
                </p>
              </div>
              <BarChart3 className="h-8 w-8 text-primary-600" />
            </div>
          </div>
        </div>

        <div className="card">
          <div className="card-content">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm font-medium text-gray-600">Total Customers</p>
                <p className="text-2xl font-bold text-gray-900">{activeCompany.customer_count}</p>
              </div>
              <Users className="h-8 w-8 text-green-600" />
            </div>
          </div>
        </div>

        <div className="card">
          <div className="card-content">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm font-medium text-gray-600">Total Expenses</p>
                <p className="text-2xl font-bold text-gray-900">{activeCompany.expense_count}</p>
              </div>
              <CreditCard className="h-8 w-8 text-red-600" />
            </div>
          </div>
        </div>

        <div className="card">
          <div className="card-content">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm font-medium text-gray-600">Low Cash Alert</p>
                <p className="text-2xl font-bold text-gray-900">
                  {activeCompany.currency_symbol}{activeCompany.low_cash_threshold.toLocaleString()}
                </p>
              </div>
              <TrendingUp className="h-8 w-8 text-orange-600" />
            </div>
          </div>
        </div>
      </div>

      {/* Charts and Recent Activity */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div className="card">
          <div className="card-header">
            <h3 className="card-title">Cash Flow Trend</h3>
          </div>
          <div className="card-content">
            <div className="h-64 flex items-center justify-center text-gray-500">
              Chart will be implemented here
            </div>
          </div>
        </div>

        <div className="card">
          <div className="card-header">
            <h3 className="card-title">Recent Activity</h3>
          </div>
          <div className="card-content">
            <div className="h-64 flex items-center justify-center text-gray-500">
              Recent transactions will be displayed here
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}