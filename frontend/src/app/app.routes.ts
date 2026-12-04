import { Routes } from '@angular/router';
import { MenuComponent } from './pages/menu/menu.component';
import { VacunasComponent } from './pages/vacunacion/vacunas/vacunas.component';
import { LoginComponent } from './pages/accounts/login/login.component';
import { LocalidadComponent } from './pages/vacunacion/localidad/localidad';
import { MadreComponent } from './pages/vacunacion/madre/madre';

export const routes: Routes = [
    {path: 'menu',component: MenuComponent},
    {path: '',component: LoginComponent},
    {path: 'vacunas',component: VacunasComponent},
    {path: 'localidades' ,component: LocalidadComponent},
    {path: 'madres' ,component: MadreComponent}
];
