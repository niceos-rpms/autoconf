Name:           autoconf
Version:        2.71
Release:        1%{?dist}
Summary:        Automatic configuration script generator
Summary(ru):    Автоматический генератор конфигурационных скриптов
License:        GPL-2.0-or-later
URL:            https://www.gnu.org/software/autoconf
Source0:        https://ftp.gnu.org/gnu/autoconf/%{name}-%{version}.tar.xz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  m4

Requires:       m4
Requires:       perl

Provides:       autoconf213
Obsoletes:      autoconf213

%description
GNU Autoconf is an extensible package of M4 macros that produce shell scripts to
automatically configure software source code packages. The generated configure
scripts can adapt builds to many Unix-like systems by checking for required
programs, libraries, and features.

%description -l ru
Autoconf — это инструмент для создания переносимых конфигурационных скриптов для
программного обеспечения. Он позволяет разработчикам писать сценарии, которые
автоматически настраивают сборку под разные системы, проверяя наличие нужных
программ, библиотек и возможностей. Autoconf генерирует файл configure,
используемый для настройки и компиляции программ на различных платформах.

%prep
%setup -q -n %{name}-%{version}

%build
%configure --disable-silent-rules
%make_build

%install
%make_install
rm -rf %{buildroot}%{_infodir}

%check
make -k check %{?_smp_mflags} TESTSUITEFLAGS="1-500"

%files
%defattr(-,root,root)
%{_bindir}/*
%{_mandir}/*/*
%{_datadir}/autoconf/*
%{_datadir}/emacs/site-lisp/

%changelog
* Wed Jan 07 2026 NiceOS Team <niceos@ncsgp.ru> - 2.71-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
