export interface PersonalsaludModel {
    id : number;
    nombre : string;
    profesion : string;
    localidad : number;
    localidad_nombre : string;
}

export interface PersonalsaludCreate{
    nombre : string;
    profesion : string;
    localidad : number;
}
