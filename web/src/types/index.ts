export interface DecodedToken {
  exp: number;
  user: UserSession;
}

export interface UserSession {
  id: number;
  name: string;
  role: string;
  avatar: string;
}

export interface State<T> {
  data: T[];
  isLoading: boolean;
}

export interface Specification {
  id: number;
  name: string;
  image: string;
}

export interface Clinic {
  id: number;
  name: string;
  image: string;
}

export interface Doctor {
  doctor_id: number;
  doctor_name: string;
  doctor_avatar: string;
  clinic_name: string;
  clinic_address: string;
  clinics_city: string;
  short_desc: string;
}
