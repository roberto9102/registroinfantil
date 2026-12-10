export enum Rol {
  SUPERVISOR = 'supervisor',
  PERSONAL_SALUD = 'personal de salud',
  FAMILIAR = 'familiar'
}

export interface UsuarioModel {
  id: number;
  username: string;
  rol: Rol;
  personal: number; 
  personal_nombre : string
  madre: number;   
  madre_nombre : string 
  is_active : boolean;
  date_joined : string;
}

export interface UsuarioCreate {
  username: string;
  password: string;
  rol: Rol;
  personal?: number | null;
  madre?: number | null;
  is_active : boolean;
}