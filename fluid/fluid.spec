%undefine __cmake_in_source_build

%global snapdate @DATE@
%global snaphash @HASH@

# The cmake-shared submodule, which GitHub leaves out of the source archive.
# Keep this in sync with the commit that the submodule points to.
%global cmakeshared_hash a80436d9482a052812bec71fa4565dd21bead198

Name:           fluid
Summary:        Library for QtQuick apps with Material Design
Version:        @VERSION@
Release:        0.1%{?snaphash:.%{snapdate}git%(echo %{snaphash} | cut -c -13)}%{?dist}
License:        MPL-2.0
Url:            https://liri.io
Source0:        https://github.com/lirios/%{name}/%{?snaphash:archive}%{!?snaphash:releases/download}/%{?snaphash}%{!?snaphash:v%{version}}/%{name}-%{?snaphash}%{!?snaphash:%{version}}.tar.gz
Source1:        https://github.com/lirios/cmake-shared/archive/%{cmakeshared_hash}/cmake-shared-%{cmakeshared_hash}.tar.gz

Requires:       qt6-qtdeclarative%{?_isa}
Requires:       qt6-qtsvg%{?_isa}

BuildRequires:  gcc-c++
BuildRequires:  cmake >= 3.25
BuildRequires:  cmake(Qt6Core) >= 6.12
BuildRequires:  cmake(Qt6CorePrivate)
BuildRequires:  cmake(Qt6Gui)
BuildRequires:  cmake(Qt6GuiPrivate)
BuildRequires:  cmake(Qt6Svg)
BuildRequires:  cmake(Qt6Qml)
BuildRequires:  cmake(Qt6Quick)
BuildRequires:  cmake(Qt6QuickPrivate)
BuildRequires:  cmake(Qt6QuickControls2)
BuildRequires:  cmake(Qt6QuickTemplates2Private)
BuildRequires:  cmake(Qt6ShaderTools)
BuildRequires:  cmake(Qt6WaylandClient)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(wayland-scanner)
BuildRequires:  liri-rpm-macros
BuildRequires:  kf6-rpm-macros
BuildRequires:  desktop-file-utils
BuildRequires:  libappstream-glib
BuildRequires:  qt6-qtbase-private-devel
BuildRequires:  qt6-qtdeclarative-devel

%description
Library for fluid and dynamic development of QtQuick apps
with the Material Design language.


%prep
%setup -q -n %{?snaphash:%{name}-%{snaphash}}%{!?snaphash:%{name}-%{version}}
mkdir -p cmake-shared
tar -xf %{SOURCE1} --strip-components=1 -C cmake-shared


%build
# The Material Symbols fonts are downloaded by CMake, so the build needs
# network access (enable_net on Copr)
%cmake_kf6 \
    -DBUILD_TESTING:BOOL=OFF \
    -DFLUID_WITH_DOCUMENTATION:BOOL=OFF
%cmake_build


%install
%cmake_install


%check
desktop-file-validate %{buildroot}%{_datadir}/applications/*.desktop
appstream-util validate-relax --nonet %{buildroot}%{_kf6_metainfodir}/*.appdata.xml


%files
%license LICENSE.MPL2
%doc AUTHORS.md README.md
%{_kf6_bindir}/fluid-gallery
%{_libdir}/libFluid.so
%{_libdir}/libFluidPrivate.so
%{_kf6_qmldir}/Fluid/
%{_kf6_metainfodir}/io.liri.Fluid.Gallery.appdata.xml
%{_datadir}/applications/io.liri.Fluid.Gallery.desktop
%{_datadir}/icons/hicolor/*/apps/io.liri.Fluid.Gallery.png
%{_datadir}/icons/hicolor/scalable/apps/io.liri.Fluid.Gallery.svg
