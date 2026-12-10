import { Routes } from '@angular/router';
import { MenuComponent } from './pages/menu/menu.component';
import { VacunasComponent } from './pages/vacunacion/vacunas/vacunas.component';
import { LoginComponent } from './pages/accounts/login/login.component';
import { LocalidadComponent } from './pages/vacunacion/localidad/localidad';
import { MadreComponent } from './pages/vacunacion/madre/madre';
import { NinoComponent } from './pages/vacunacion/nino/nino';
import { TipovacunaComponent } from './pages/vacunacion/tipovacuna/tipovacuna';
import { PersonasaludComponent } from './pages/vacunacion/personasalud/personasalud';
import { UsuarioComponent } from './pages/accounts/usuario/usuario';

export const routes: Routes = [
    {path: 'menu',component: MenuComponent},
    {path: '',component: LoginComponent},
    {path: 'vacunas',component: VacunasComponent},
    {path: 'localidades' ,component: LocalidadComponent},
    {path: 'madres' ,component: MadreComponent},
    {path: 'ninos' ,component: NinoComponent},
    {path: 'tipovacunas' ,component: TipovacunaComponent},
    {path: 'personalsalud' ,component: PersonasaludComponent},
    {path: 'usuarios' ,component: UsuarioComponent}
];
