export interface VacunaModel {
  id: number;
  nino: number;
  nino_nombre: string;
  tipo_vacuna: number;
  vacuna_nombre: string;  
  fecha_aplicacion: string;
  personal?: number;
  personal_nombre?: string;
}

export interface VacunaCreate {
  nino: number;
  tipo_vacuna: number;
  fecha_aplicacion?: string; // Opcional si tu modelo Django usa auto_now_add o default
}
