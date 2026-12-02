import { Component } from '@angular/core';
import { inject, Injectable } from '@angular/core';
import { VacunaModel } from '../../../models/vacuna';
import { VacunaService } from '../../../services/vacunacion/vacuna';
import { signal } from '@angular/core';
import { FormsModule } from '@angular/forms';

@Component({
  imports : [FormsModule],
  selector: 'app-vacunas',
  styleUrl: './vacunas.component.css',
  templateUrl: './vacunas.component.html',
})
export class VacunasComponent {
  private vacunaService = inject(VacunaService);
  vacunas = signal<VacunaModel[]>([]);
  error = signal<string | null>(null);
  mostrar = signal<'listar' | 'crear' | 'actualizar' | 'eliminar'>('listar');
  
    mostrarVacunas() {
  this.vacunaService.getAll().subscribe({
      next: (data) =>{ this.vacunas.set(data)},
      error: (err) => {console.error('Error al cargar vacunas:', err)
        this.error.set('Error al cargar vacunas')
      }
    });
  }

    mostrarLista() {
    this.mostrar.set('listar');
  }

  mostrarCrear() {
    this.mostrar.set('crear');
  }

  mostrarActualizar() {
    this.mostrar.set('actualizar');
  }

  mostrarEliminar() {
    this.mostrar.set('eliminar');
}
}
