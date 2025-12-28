%bcond tests 1

Name:		bats-support
Version:	0.3.0
Release:	1
Source0:	https://github.com/bats-core/bats-support/archive/v%{version}/%{name}-%{version}.tar.gz
Summary:	Supporting library for Bats test helpers
URL:		https://github.com/bats-core/bats-support
License:	BSD-0-Clause
Group:		Development/Tools
BuildArch:	noarch
BuildRequires:	bash
BuildRequires:	bats
BuildRequires:	coreutils
Requires:	bash
Requires:	bats

%description
%{name} is a supporting library providing common functions
to test helper libraries written for Bats.

Features:
    error reporting
    output formatting
    language tools

%prep
%autosetup -p1

%install
install -Dm 644 *.bash -t "%{buildroot}%{_prefix}/lib/bats/%{name}"
install -Dm 644 src/*.bash -t "%{buildroot}%{_prefix}/lib/bats/%{name}/src"

%if %{with tests}
%check
bats --jobs "$(nproc)" --tap test
%endif

%files
%doc README.md
%license LICENSE
%{_prefix}/lib/bats/%{name}
