# Maintainer: Lev Velykoivanenko <velykoivanenko.lev@gmail.com>
# Contributor:
pkgname=python-pygments-sdc
pkgver=1.0.0
pkgrel=1
pkgdesc="SDC color scheme for pygments."
arch=("any")
url="https://www.github.com/AbysmalBiscuit"
license=('GPL')
depends=("python" "python-pygments")
makedepends=("perl")
source=("file://sdc.py")
sha256sums=("8a238575e2ad4120049d85d81ae62dc9d14d494caf53ae51ad76ad12d5ee931f")

package() {
  python_version=$(pacman -Q python | perl -pe 's:.* (\d\.\d).*:\1:')
  pygments_styles_dir="usr/lib/python${python_version}/site-packages/pygments/styles"
  cd "${pkgdir}"
  mkdir -p "./${pygments_styles_dir}"

  cp "${srcdir}/sdc.py" "${pkgdir}/${pygments_styles_dir}/"
}
