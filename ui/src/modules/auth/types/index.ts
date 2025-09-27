export interface LoginResponse {
  key: string;
}

export interface User {
  pk: number;
  username: string;
  email: string;
  first_name: string;
  last_name: string;
}

export interface RegistrationPayload {
  username: string;
  email: string;
  password1: string;
  password2: string;
}

export interface UpdatePasswordPayload {
  old_password: string;
  new_password1: string;
  new_password2: string;
}
