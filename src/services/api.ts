import type {
  AdminOverview,
  DashboardCase,
  DoctorComparison,
  PatientStatusFilter,
  Reviewer,
  AdminStats,
  AIValidation,
  AIVerdict,
  ClinicalReview,
  ConsentEvent,
  ConsentText,
  DashboardMetrics,
  DataRequestStatus,
  DataRequestSummary,
  DataRequestType,
  DataSubjectRequest,
  ErrorLogEntry,
  ErrorTypeCount,
  TokenResponse,
  DicomMetadata,
  ModelPerformanceReport,
  ReportRecord,
  ReportSignature,
  ReviewInput,
  AppNotification,
  QueueItem,
  TriageConfig,
  TriageParams,
  TriageResult,
  AuditEntry,
  CaseImage,
  ExamType,
  InferenceResult,
  InferenceStatus,
  Laterality,
  CaseStatus,
  CaseSymptoms,
  ClinicalCase,
  TriageLevel,
  Me,
  Page,
  Patient,
  PatientInput,
  UserAccount,
  UserCreateInput,
  UserUpdateInput,
  TimelineEvent,
} from '../types';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

export interface ApiResponse<T> {
  data?: T;
  error?: string;
  status: number;
}

export interface DashboardFilters {
  from?: string;
  to?: string;
  alta_pending_hours?: number;
  level?: TriageLevel;
  medico_id?: number;
}

/** Parámetros de búsqueda sin los vacíos. */
function query(filters: object): string {
  const params = new URLSearchParams();
  Object.entries(filters).forEach(([k, v]) => {
    if (v !== undefined && v !== null && v !== '') params.append(k, String(v));
  });
  return params.toString();
}

class ApiClient {
  private baseURL: string;

  constructor(baseURL: string) {
    this.baseURL = baseURL;
  }

  private getToken(): string | null {
    return localStorage.getItem('auth_token');
  }

  setToken(token: string | null) {
    if (token) {
      localStorage.setItem('auth_token', token);
    } else {
      localStorage.removeItem('auth_token');
    }
  }

  /** Renueva el token de la sesión (lo pide la interfaz mientras hay actividad). */
  async refreshSession(): Promise<boolean> {
    const r = await this.request<TokenResponse>('/auth/refresh', { method: 'POST' });
    if (r.data?.access_token) {
      this.setToken(r.data.access_token);
      return true;
    }
    return false;
  }

  /** Ante un 401 con sesión activa: cerrar sesión y volver al login. */
  private handleUnauthorized() {
    if (this.getToken()) {
      this.setToken(null);
      window.location.reload();
    }
  }

  private authHeaders(): Record<string, string> {
    const token = this.getToken();
    return token ? { Authorization: `Bearer ${token}` } : {};
  }

  private static errorMessage(data: unknown, status: number): string {
    if (data && typeof data === 'object' && 'detail' in data) {
      const detail = (data as { detail: unknown }).detail;
      if (typeof detail === 'string') return detail;
      if (Array.isArray(detail) && detail.length > 0) {
        const first = detail[0] as { msg?: string };
        return first.msg ? `Datos inválidos: ${first.msg}` : 'Datos inválidos';
      }
    }
    return `Error ${status}`;
  }

  private async request<T>(
    endpoint: string,
    options: RequestInit = {}
  ): Promise<ApiResponse<T>> {
    const url = `${this.baseURL}${endpoint}`;
    const headers: Record<string, string> = {
      'Content-Type': 'application/json',
      ...(options.headers as Record<string, string> | undefined),
      ...this.authHeaders(),
    };

    try {
      const response = await fetch(url, { ...options, headers });

      const contentType = response.headers.get('content-type');
      let data: unknown = null;
      if (contentType && contentType.includes('application/json')) {
        try {
          data = await response.json();
        } catch {
          return { error: 'Respuesta inválida del servidor', status: response.status };
        }
      } else if (response.status !== 204) {
        return {
          error: `Error del servidor (${response.status})`,
          status: response.status,
        };
      }

      if (!response.ok) {
        if (response.status === 401) this.handleUnauthorized();
        return { error: ApiClient.errorMessage(data, response.status), status: response.status };
      }

      return { data: data as T, status: response.status };
    } catch (error) {
      return {
        error: error instanceof Error ? error.message : 'Error de red',
        status: 0,
      };
    }
  }

  async login(rut: string, password: string) {
    return this.request<TokenResponse>('/auth/login', {
      method: 'POST',
      body: JSON.stringify({ rut, password }),
    });
  }

  /** Cambia la contraseña; el backend revoca los tokens anteriores y entrega uno nuevo. */
  async changePassword(currentPassword: string, newPassword: string) {
    const r = await this.request<TokenResponse>('/auth/change-password', {
      method: 'POST',
      body: JSON.stringify({ current_password: currentPassword, new_password: newPassword }),
    });
    if (r.data?.access_token) this.setToken(r.data.access_token);
    return r;
  }

  async getMe() {
    return this.request<Me>('/auth/me');
  }

  async changeEmail(email: string, currentPassword: string) {
    return this.request<Me>('/auth/me/email', {
      method: 'PUT',
      body: JSON.stringify({ email, current_password: currentPassword }),
    });
  }

  // --- Pacientes -----------------------------------------------------------
  async createPatient(data: PatientInput) {
    return this.request<Patient>('/patients', { method: 'POST', body: JSON.stringify(data) });
  }

  async updatePatient(id: number, data: Partial<PatientInput>) {
    return this.request<Patient>(`/patients/${id}`, { method: 'PUT', body: JSON.stringify(data) });
  }

  async getPatient(id: number) {
    return this.request<Patient>(`/patients/${id}`);
  }

  async pagePatients(filters: { search?: string; status?: PatientStatusFilter; include_blocked?: boolean; page?: number; size?: number } = {}) {
    return this.request<Page<Patient>>(`/patients/page?${query(filters)}`);
  }

  async searchPatients(search?: string, includeBlocked = false, status?: PatientStatusFilter) {
    const params = new URLSearchParams();
    if (search) params.append('search', search);
    if (includeBlocked) params.append('include_blocked', 'true');
    if (status) params.append('status', status);
    return this.request<Patient[]>(`/patients?${params.toString()}`);
  }

  // --- Privacidad (Ley 21.719) --------------------------------------------
  async getConsentText() {
    return this.request<ConsentText>('/privacy/consent-text');
  }

  async getConsentTextVersion(version: string) {
    return this.request<ConsentText>(`/privacy/consent-texts/${encodeURIComponent(version)}`);
  }

  async grantConsent(patientId: number, consentTextVersion: string) {
    return this.request<Patient>(`/patients/${patientId}/consent`, {
      method: 'POST',
      body: JSON.stringify({ consent_text_version: consentTextVersion }),
    });
  }

  async withdrawConsent(patientId: number, reason: string) {
    return this.request<Patient>(`/patients/${patientId}/consent/withdraw`, {
      method: 'POST',
      body: JSON.stringify({ reason: reason || null }),
    });
  }

  async consentEvents(patientId: number) {
    return this.request<ConsentEvent[]>(`/patients/${patientId}/consent/events`);
  }

  async getPatientTimeline(patientId: number) {
    return this.request<TimelineEvent[]>(`/patients/${patientId}/timeline`);
  }

  async blockPatient(patientId: number, reason: string) {
    return this.request<Patient>(`/patients/${patientId}/block`, { method: 'POST', body: JSON.stringify({ reason }) });
  }

  async deletePatient(patientId: number) {
    return this.request<null>(`/patients/${patientId}`, { method: 'DELETE' });
  }

  async unblockPatient(patientId: number) {
    return this.request<Patient>(`/patients/${patientId}/unblock`, { method: 'POST' });
  }

  async exportPatient(patientId: number) {
    return this.request<Record<string, unknown>>(`/patients/${patientId}/export`);
  }

  async createDataRequest(patientId: number, data: { request_type: DataRequestType; detail?: string; received_at?: string }) {
    return this.request<DataSubjectRequest>(`/patients/${patientId}/requests`, {
      method: 'POST',
      body: JSON.stringify(data),
    });
  }

  async listDataRequests(filters: { status?: DataRequestStatus; overdue?: boolean; patient_id?: number }) {
    const params = new URLSearchParams();
    Object.entries(filters).forEach(([k, v]) => {
      if (v !== undefined && v !== false) params.append(k, String(v));
    });
    return this.request<DataSubjectRequest[]>(`/privacy/requests?${params.toString()}`);
  }

  async updateDataRequest(id: number, data: { status: DataRequestStatus; resolution?: string }) {
    return this.request<DataSubjectRequest>(`/privacy/requests/${id}`, {
      method: 'PATCH',
      body: JSON.stringify(data),
    });
  }

  async dataRequestsSummary() {
    return this.request<DataRequestSummary>('/privacy/requests/summary');
  }

  // --- Casos ---------------------------------------------------------------
  async createCase(data: CaseSymptoms & { patient_id: number }) {
    return this.request<ClinicalCase>('/cases', { method: 'POST', body: JSON.stringify(data) });
  }

  async getCases(filters: { status?: CaseStatus; level?: TriageLevel; patient_id?: number; code?: string; q?: string; from?: string; to?: string; page?: number; size?: number } = {}) {
    const params = new URLSearchParams();
    Object.entries(filters).forEach(([k, v]) => {
      if (v !== undefined) params.append(k, String(v));
    });
    return this.request<Page<ClinicalCase>>(`/cases?${params.toString()}`);
  }

  async getCase(caseId: number) {
    return this.request<ClinicalCase>(`/cases/${caseId}`);
  }

  async updateCase(caseId: number, data: Partial<CaseSymptoms>) {
    return this.request<ClinicalCase>(`/cases/${caseId}`, { method: 'PATCH', body: JSON.stringify(data) });
  }

  // --- Imágenes ------------------------------------------------------------
  /** Sube una imagen con progreso real (XMLHttpRequest expone upload.onprogress; fetch no). */
  uploadImage(
    caseId: number,
    file: Blob,
    filename: string,
    meta: { exam_type: ExamType; laterality?: Laterality | null },
    onProgress?: (percent: number) => void
  ): Promise<ApiResponse<CaseImage>> {
    const form = new FormData();
    form.append('file', file, filename);
    form.append('exam_type', meta.exam_type);
    if (meta.laterality) form.append('laterality', meta.laterality);

    return new Promise((resolve) => {
      const xhr = new XMLHttpRequest();
      xhr.open('POST', `${this.baseURL}/cases/${caseId}/images`);
      const headers = this.authHeaders();
      Object.entries(headers).forEach(([k, v]) => xhr.setRequestHeader(k, v));
      xhr.upload.onprogress = (e) => {
        if (e.lengthComputable && onProgress) onProgress(Math.round((e.loaded / e.total) * 100));
      };
      xhr.onload = () => {
        let data: unknown = null;
        try {
          data = JSON.parse(xhr.responseText);
        } catch {
          data = null;
        }
        if (xhr.status >= 200 && xhr.status < 300) {
          resolve({ data: data as CaseImage, status: xhr.status });
        } else {
          if (xhr.status === 401) this.handleUnauthorized();
          resolve({ error: ApiClient.errorMessage(data, xhr.status), status: xhr.status });
        }
      };
      xhr.onerror = () => resolve({ error: 'Error de red al subir la imagen', status: 0 });
      xhr.send(form);
    });
  }

  async listImages(caseId: number) {
    return this.request<CaseImage[]>(`/cases/${caseId}/images`);
  }

  async getInference(caseId: number, imageId: number) {
    return this.request<InferenceResult>(`/cases/${caseId}/images/${imageId}/inference`);
  }

  /** Descarga la imagen con el header Authorization y devuelve un object URL (no se expone el token en la URL). */
  /** Vuelve a analizar la imagen con el modelo real (sin resultado o con el respaldo simulado). */
  async retryInference(caseId: number, imageId: number) {
    return this.request<InferenceResult>(`/cases/${caseId}/images/${imageId}/inference/retry`, { method: 'POST' });
  }

  async getInferenceStatus() {
    return this.request<InferenceStatus>('/inference/status');
  }

  async fetchImageBlob(caseId: number, imageId: number): Promise<Blob | null> {
    try {
      const response = await fetch(`${this.baseURL}/cases/${caseId}/images/${imageId}/file`, {
        headers: this.authHeaders(),
      });
      if (response.status === 401) this.handleUnauthorized();
      if (!response.ok) return null;
      return await response.blob();
    } catch {
      return null;
    }
  }

  // --- Triage ----------------------------------------------------------------
  async getTriage(caseId: number) {
    return this.request<TriageResult>(`/cases/${caseId}/triage`);
  }

  async getTriageHistory(caseId: number) {
    return this.request<TriageResult[]>(`/cases/${caseId}/triage/history`);
  }

  async recalculateTriage(caseId: number) {
    return this.request<TriageResult>(`/cases/${caseId}/triage`, { method: 'POST' });
  }

  async overrideTriage(caseId: number, level: TriageLevel, reason: string) {
    return this.request<TriageResult>(`/cases/${caseId}/triage/override`, {
      method: 'POST',
      body: JSON.stringify({ level, reason }),
    });
  }

  async getQueue(includeInReview = true) {
    return this.request<QueueItem[]>(`/triage/queue?include_in_review=${includeInReview}`);
  }

  async getTriageConfig() {
    return this.request<TriageConfig>('/triage/config');
  }

  async getTriageConfigHistory() {
    return this.request<TriageConfig[]>('/triage/config/history');
  }

  async createTriageConfig(params: TriageParams, change_reason: string) {
    return this.request<{ config: TriageConfig; recalculated_cases: number }>('/triage/config', {
      method: 'POST',
      body: JSON.stringify({ params, change_reason }),
    });
  }

  // --- Notificaciones ------------------------------------------------------
  async getNotifications(unreadOnly = false) {
    return this.request<AppNotification[]>(`/notifications?unread_only=${unreadOnly}`);
  }

  async markNotificationRead(id: number) {
    return this.request<AppNotification>(`/notifications/${id}/read`, { method: 'PATCH' });
  }

  // --- Revisión médica y reportes -----------------------------------------
  async validateAI(caseId: number, imageId: number, verdict: AIVerdict, comment?: string) {
    return this.request<AIValidation>(`/cases/${caseId}/images/${imageId}/validation`, {
      method: 'PUT',
      body: JSON.stringify({ verdict, comment: comment || null }),
    });
  }

  async takeCase(caseId: number) {
    return this.request<ClinicalCase>(`/cases/${caseId}/take`, { method: 'POST' });
  }

  async createReview(caseId: number, data: ReviewInput) {
    return this.request<ClinicalReview>(`/cases/${caseId}/review`, { method: 'POST', body: JSON.stringify(data) });
  }

  async getReview(caseId: number) {
    return this.request<ClinicalReview>(`/cases/${caseId}/review`);
  }

  async getReportMetadata(caseId: number) {
    return this.request<DicomMetadata>(`/cases/${caseId}/reports/metadata`);
  }

  async registerReport(caseId: number, contentHash: string) {
    return this.request<ReportRecord>(`/cases/${caseId}/reports`, {
      method: 'POST',
      body: JSON.stringify({ content_hash: contentHash }),
    });
  }

  async listReports(caseId: number) {
    return this.request<ReportRecord[]>(`/cases/${caseId}/reports`);
  }

  async signReport(caseId: number, password: string) {
    return this.request<ReportSignature>(`/cases/${caseId}/reports/signature`, {
      method: 'POST',
      body: JSON.stringify({ password }),
    });
  }

  async getReportSignature(caseId: number) {
    return this.request<ReportSignature>(`/cases/${caseId}/reports/signature`);
  }

  // --- Dashboard -------------------------------------------------------------
  async getDashboard(filters: DashboardFilters = {}) {
    return this.request<DashboardMetrics>(`/dashboard/metrics?${query(filters)}`);
  }

  async getDashboardCases(filters: DashboardFilters = {}) {
    return this.request<DashboardCase[]>(`/dashboard/cases?${query(filters)}`);
  }

  async getReviewers() {
    return this.request<Reviewer[]>('/dashboard/reviewers');
  }

  /** Comparador de médicos (jefatura, personal administrativo y administrador). Sin ids, todos los médicos activos. */
  async compareDoctors(filters: { ids?: number[]; specialty?: string; from?: string; to?: string } = {}) {
    const params = new URLSearchParams();
    filters.ids?.forEach((id) => params.append('ids', String(id)));
    if (filters.specialty) params.append('specialty', filters.specialty);
    if (filters.from) params.append('from', filters.from);
    if (filters.to) params.append('to', filters.to);
    return this.request<DoctorComparison>(`/dashboard/doctors/compare?${params.toString()}`);
  }

  async getModelPerformance(filters: { from?: string; to?: string } = {}) {
    const params = new URLSearchParams();
    Object.entries(filters).forEach(([k, v]) => {
      if (v !== undefined && v !== '') params.append(k, String(v));
    });
    return this.request<ModelPerformanceReport>(`/dashboard/model-performance?${params.toString()}`);
  }

  // --- Administración (solo ADMIN) ---------------------------------------
  async getAdminOverview() {
    return this.request<AdminOverview>('/admin/overview');
  }

  async getAdminStats() {
    return this.request<AdminStats>('/admin/stats');
  }

  async listUsers() {
    return this.request<UserAccount[]>('/admin/users');
  }

  async createUser(data: UserCreateInput) {
    return this.request<UserAccount>('/admin/users', { method: 'POST', body: JSON.stringify(data) });
  }

  async updateUser(id: number, data: UserUpdateInput) {
    return this.request<UserAccount>(`/admin/users/${id}`, {
      method: 'PATCH',
      body: JSON.stringify(data),
    });
  }

  async resendActivation(id: number) {
    return this.request<{ sent: boolean }>(`/admin/users/${id}/resend-activation`, { method: 'POST' });
  }

  // --- Activación de cuenta (link del email; sin sesión) -------------------

  async getActivation(token: string) {
    return this.request<{ first_name: string; email: string }>(
      `/auth/activation?token=${encodeURIComponent(token)}`,
    );
  }

  async activateAccount(token: string, password: string) {
    const r = await this.request<TokenResponse>('/auth/activate', {
      method: 'POST',
      body: JSON.stringify({ token, password }),
    });
    if (r.data?.access_token) this.setToken(r.data.access_token);
    return r;
  }

  async unlockUser(id: number) {
    return this.request<UserAccount>(`/admin/users/${id}/unlock`, { method: 'POST' });
  }

  async listErrors(filters: { error_type?: string; status_code?: number; from?: string; to?: string; page?: number; size?: number }) {
    const params = new URLSearchParams();
    Object.entries(filters).forEach(([k, v]) => {
      if (v !== undefined && v !== '') params.append(k, String(v));
    });
    return this.request<Page<ErrorLogEntry>>(`/admin/errors?${params.toString()}`);
  }

  async listErrorTypes() {
    return this.request<ErrorTypeCount[]>('/admin/errors/types');
  }

  async listAudit(filters: { action?: string; entity?: string; user_id?: number; from?: string; to?: string; page?: number; size?: number }) {
    const params = new URLSearchParams();
    Object.entries(filters).forEach(([k, v]) => {
      if (v !== undefined && v !== '') params.append(k, String(v));
    });
    return this.request<Page<AuditEntry>>(`/admin/audit?${params.toString()}`);
  }
}

export const apiClient = new ApiClient(API_BASE_URL);