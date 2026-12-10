export interface TipovacunaModel {
    id : number;
    nombre : string;
    edad_recomendada_meses : number
}

export interface TipovacunaCreate {
    nombre : string;
    edad_recomendada_meses : number
}
