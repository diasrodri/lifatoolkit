subroutine lj_forces(pos, box, n, sigma, epsilon, forces, energy)
  implicit none
  integer, intent(in) :: n
  real(8), intent(in) :: pos(3,n), box(3), sigma, epsilon
  real(8), intent(out) :: forces(3,n), energy
  integer :: i, j
  real(8) :: dr(3), r2, sr2, sr6, sr12, f

  forces = 0.0d0
  energy = 0.0d0

  do i = 1, n-1
    do j = i+1, n
      dr = pos(:,i) - pos(:,j)
      dr = dr - box * anint(dr / box)
      r2 = sum(dr*dr)
      sr2 = sigma*sigma / r2
      sr6 = sr2*sr2*sr2
      sr12 = sr6*sr6
      energy = energy + 4.0d0*epsilon*(sr12 - sr6)
      f = 24.0d0*epsilon*(2.0d0*sr12 - sr6) / r2
      forces(:,i) = forces(:,i) + f*dr
      forces(:,j) = forces(:,j) - f*dr
    end do
  end do
end subroutine lj_forces
