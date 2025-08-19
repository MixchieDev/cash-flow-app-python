// Core types for the Cash Flow Management System

export interface User {
  id: number
  email: string
  full_name: string
  phone?: string
  timezone: string
  avatar_url?: string
  is_active: boolean
  created_at: string
}

export interface Company {
  id: number
  name: string
  description?: string
  starting_balance: number
  low_cash_threshold: number
  vat_enabled: boolean
  vat_rate: number
  currency_code: string
  currency_symbol: string
  address?: string
  phone?: string
  email?: string
  website?: string
  tax_id?: string
  owner_id: number
  created_at: string
  updated_at?: string
  is_active: boolean
}

export interface CompanyDetail extends Company {
  owner: User
  user_count: number
  customer_count: number
  expense_count: number
  current_balance: number
}

export interface ExpenseCategory {
  id: number
  name: string
  description?: string
  color?: string
  company_id: number
  created_at: string
  updated_at?: string
}

export type PaymentFrequency = 
  | 'one-time'
  | 'daily'
  | 'weekly'
  | 'bi-weekly'
  | 'semi-monthly'
  | 'monthly'
  | 'bi-monthly'
  | 'quarterly'
  | 'semi-annually'
  | 'annually'

export type CustomerStatus = 'active' | 'inactive' | 'suspended' | 'archived'
export type PaymentStatus = 'on-time' | 'overdue' | 'paid' | 'pending'

export interface Customer {
  id: number
  name: string
  email?: string
  phone?: string
  address?: string
  amount: number
  frequency: PaymentFrequency
  payment_date?: number
  one_time_payment_date?: string
  vat_applicable: boolean
  status: CustomerStatus
  last_paid?: string
  remarks?: string
  category?: string
  company_id: number
  created_at: string
  updated_at?: string
  total_amount: number
  vat_amount: number
}

export interface Expense {
  id: number
  name: string
  description?: string
  amount: number
  frequency: PaymentFrequency
  payment_date?: number
  one_time_payment_date?: string
  vendor_name?: string
  vendor_contact?: string
  vendor_address?: string
  category_id?: number
  company_id: number
  is_active: boolean
  created_at: string
  updated_at?: string
}

export type TransactionType = 'income' | 'expense' | 'transfer' | 'adjustment'
export type TransactionSource = 'manual' | 'scheduled' | 'imported' | 'automated'

export interface Transaction {
  id: number
  description: string
  amount: number
  type: TransactionType
  source: TransactionSource
  date: string
  customer_id?: number
  expense_id?: number
  company_id: number
  scheduled_payment_id?: number
  notes?: string
  reference_number?: string
  tags?: string
  is_recurring: boolean
  is_reconciled: boolean
  created_at: string
  updated_at?: string
  signed_amount: number
}

export interface CashFlowData {
  date: string
  balance: number
  inflow: number
  outflow: number
  net: number
  is_projected?: boolean
}

export interface CashFlowSummary {
  opening_balance: number
  total_inflow: number
  total_outflow: number
  closing_balance: number
  net_flow: number
  transaction_count: number
}

export interface CustomerSummary {
  total_customers: number
  active_customers: number
  total_arrears: number
  overdue_accounts: number
}

// API Request/Response types
export interface LoginRequest {
  username: string  // email
  password: string
}

export interface LoginResponse {
  access_token: string
  token_type: string
  user: User
}

export interface RegisterRequest {
  email: string
  full_name: string
  password: string
  phone?: string
  timezone?: string
}

export interface CompanyCreateRequest {
  name: string
  description?: string
  starting_balance?: number
  low_cash_threshold?: number
  vat_enabled?: boolean
  vat_rate?: number
  currency_code?: string
  currency_symbol?: string
  address?: string
  phone?: string
  email?: string
  website?: string
  tax_id?: string
}

export interface CustomerCreateRequest {
  name: string
  email?: string
  phone?: string
  address?: string
  amount: number
  frequency: PaymentFrequency
  payment_date?: number
  one_time_payment_date?: string
  vat_applicable?: boolean
  remarks?: string
  category?: string
}

export interface TransactionCreateRequest {
  description: string
  amount: number
  type: TransactionType
  date: string
  customer_id?: number
  expense_id?: number
  notes?: string
  reference_number?: string
  tags?: string
}