# RU: Дополнительные (author) тесты выключены по умолчанию.
# EN: Additional (author) tests are disabled by default.
%bcond_with extra_tests

Name:           perl-Dist-CheckConflicts
Version:        0.11
Release:        1%{?dist}
Summary:        Declare version conflicts for your dist
Summary(ru):    Объявление конфликтов версий для дистрибутива

License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/Dist-CheckConflicts
Source0:        https://cpan.metacpan.org/modules/by-module/Dist/Dist-CheckConflicts-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl(Module::Runtime) >= 0.009
BuildRequires:  perl(Test::More) >= 0.88
%if %{with extra_tests}
BuildRequires:  perl(Pod::Coverage::TrustPod)
BuildRequires:  perl(Test::EOL)
BuildRequires:  perl(Test::NoTabs)
BuildRequires:  perl(Test::Pod) >= 1.41
BuildRequires:  perl(Test::Pod::Coverage) >= 1.08
%endif

Requires:       perl(Module::Runtime) >= 0.009

%{?perl_default_filter}

%description
CPAN clients historically have had no standard way to express conflicting
downstream dependencies. This module provides a mechanism to declare conflicting
versions of other modules and handle them after installation, helping users
manage upgrades when APIs change in incompatible ways.

%description -l ru
У CPAN-клиентов долгое время не было стандартного способа описывать конфликтующие
«вниз по цепочке» зависимости. Модуль позволяет отдельно задавать конфликтующие
версии других модулей и обрабатывать их после установки, что помогает при
обновлениях, когда API меняется несовместимо.

%prep
%autosetup -n Dist-CheckConflicts-%{version}

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor

%make_build

%install
make pure_install DESTDIR=%{buildroot}

%perl_process_packlist
%perl_gen_filelist

%{_fixperms} -c %{buildroot}

%check
%make_build test
%if %{with extra_tests}
%make_build test TEST_FILES="$(echo $(find xt/ -name '*.t'))"
%endif

%files -f %{name}.files
%license LICENSE
%doc Changes README

%changelog
* Tue Jan 20 2026 NiceOS Team <niceos@ncsgp.ru> - 0.11-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
