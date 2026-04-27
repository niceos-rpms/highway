%bcond_with     32bit
%bcond_with     tests
%bcond_without  doc

Name:           highway
Version:        1.3.0
Release:        1%{?dist}
Summary:        Performance-portable SIMD library
Summary(ru):    SIMD-библиотека с переносимой производительностью
License:        Apache-2.0
URL:            https://github.com/google/highway
Source0:        %{url}/archive/%{version}/%{name}-%{version}.tar.gz

# RU: Патчи из upstream для корректного определения новых версий clang.
# EN: Upstream patches to properly detect newer clang versions.
Patch0:         https://src.fedoraproject.org/rpms/highway/raw/rawhide/f/0001-Detect-clang-19-20-21-also-allow-user-override.patch
Patch1:         https://src.fedoraproject.org/rpms/highway/raw/rawhide/f/0002-Detect-not-yet-released-clang-22-for-users-building-.patch
Patch2:         https://src.fedoraproject.org/rpms/highway/raw/rawhide/f/0003-SVE-still-broken-on-Clang-22-msan-fail-on-svcnt.patch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  libatomic_ops

%if %{with tests}
BuildRequires:  gtest-devel
%endif

%description
Highway is a C++ library for SIMD (Single Instruction, Multiple Data), i.e.
applying the same operation to multiple lanes, with a focus on performance
portability across architectures and compilers.

%description -l ru
Highway — C++ библиотека SIMD (Single Instruction, Multiple Data), то есть
выполнения одной и той же операции над несколькими «линиями» данных, с упором
на переносимость производительности между архитектурами и компиляторами.

%package devel
Summary:        Development files for Highway
Summary(ru):    Файлы для разработки Highway
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description -n %{name}-devel
Header files, pkg-config metadata and CMake configuration files for Highway.

%description -l ru -n %{name}-devel
Заголовочные файлы, метаданные pkg-config и CMake-конфиги для Highway.

%package doc
Summary:        Highway documentation
Summary(ru):    Документация Highway
BuildArch:      noarch

%description -n %{name}-doc
Documentation and examples for Highway.

%description -l ru -n %{name}-doc
Документация и примеры для Highway.

%if %{with 32bit}
%ifarch x86_64
%package_32bit
%endif
%endif

%prep
%autosetup -n %{name}-%{version} -p1

%build
%if %{with tests}
%global _highway_build_testing ON
%else
%global _highway_build_testing OFF
%endif

%cmake \
    -DHWY_SYSTEM_GTEST:BOOL=ON \
    -DHWY_CMAKE_RVV:BOOL=OFF \
    -DBUILD_TESTING:BOOL=%{_highway_build_testing} 
%cmake_build

%if %{with 32bit}
%ifarch x86_64
%cmake32  \
    -DHWY_SYSTEM_GTEST:BOOL=ON \
    -DHWY_CMAKE_RVV:BOOL=OFF \
    -DBUILD_TESTING:BOOL=%{_highway_build_testing} 
%cmake32_build
%endif
%endif

%install
%cmake_install

%if %{with 32bit}
%ifarch x86_64
%cmake32_install
%endif
%endif

%check
%if %{with tests}
%ctest
%endif

%ldconfig_scriptlets

%files
%license LICENSE
%{_libdir}/libhwy.so.1
%{_libdir}/libhwy.so.%{version}
%{_libdir}/libhwy_contrib.so.1
%{_libdir}/libhwy_contrib.so.%{version}
%{_libdir}/libhwy_test.so.1
%{_libdir}/libhwy_test.so.%{version}

%files -n %{name}-devel
%{_includedir}/hwy/
%{_libdir}/cmake/hwy/
%{_libdir}/libhwy.so
%{_libdir}/libhwy_contrib.so
%{_libdir}/libhwy_test.so
%{_libdir}/pkgconfig/libhwy.pc
%{_libdir}/pkgconfig/libhwy-contrib.pc
%{_libdir}/pkgconfig/libhwy-test.pc

%files -n %{name}-doc
%doc g3doc hwy/examples

%if %{with 32bit}
%ifarch x86_64
%files_32bit
%endif
%endif

%changelog
* Mon Jan 12 2026 NiceOS Team <niceos@ncsgp.ru> - 1.3.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
