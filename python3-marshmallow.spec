#
# Conditional build:
%bcond_without	doc	# Sphinx documentation
%bcond_without	tests	# unit tests

Summary:	Lightweight library for converting complex datatypes to and from native Python datatypes
Summary(pl.UTF-8):	Lekka biblioteka do konwersji złożonych typów danych do/z natywnych typów Pythona
Name:		python3-marshmallow
Version:	4.1.1
Release:	1
License:	MIT
Group:		Libraries/Python
#Source0Download: https://pypi.org/simple/marshmallow/
Source0:	https://files.pythonhosted.org/packages/source/m/marshmallow/marshmallow-%{version}.tar.gz
# Source0-md5:	952ff36b25ca99d60f7e0d79bb90188a
Patch0:		marshmallow-tests.patch
URL:		https://pypi.org/project/marshmallow/
BuildRequires:	python3-build
BuildRequires:	python3-flit_core < 4
BuildRequires:	python3-installer
BuildRequires:	python3-modules >= 1:3.10
%if %{with tests}
BuildRequires:	python3-pytest
BuildRequires:	python3-simplejson
%if "%{_ver_lt %{py3_ver} 3.11}" == "1"
BuildRequires:	python3-backports.datetime.fromisoformat
BuildRequires:	python3-typing_extensions
%endif
%endif
BuildRequires:	rpm-pythonprov
BuildRequires:	rpmbuild(macros) >= 2.044
%if %{with doc}
BuildRequires:	python3-autodocsumm >= 0.2.14
BuildRequires:	python3-furo >= 2025.9.25
BuildRequires:	python3-sphinx_copybutton >= 0.5.2
BuildRequires:	python3-sphinx_issues >= 5.0.1
BuildRequires:	python3-sphinxext.opengraph >= 0.13.0
BuildRequires:	sphinx-pdg-3 >= 8.2.3
%endif
Requires:	python3-modules >= 1:3.10
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
marshmallow is an ORM/ODM/framework-agnostic library for converting
complex datatypes, such as objects, to and from native Python
datatypes.

%description -l pl.UTF-8
marshmallow to niezależna od ORM/ODM/szkieletu biblioteka do konwersji
złożonych typów danych, takich jak obiekty, na i z natywnych typów
danych Pythona.

%package apidocs
Summary:	API documentation for Python marshmallow module
Summary(pl.UTF-8):	Dokumentacja API modułu Pythona marshmallow
Group:		Documentation

%description apidocs
API documentation for Python marshmallow module.

%description apidocs -l pl.UTF-8
Dokumentacja API modułu Pythona marshmallow.

%prep
%setup -q -n marshmallow-%{version}
%patch -P0 -p1

%build
%py3_build_pyproject

%if %{with tests}
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 \
PYTHONPATH=$(pwd)/src \
%{__python3} -m pytest tests
%endif

%if %{with doc}
%{__python3} -m zipfile -e build-3/*.whl build-3-doc
PYTHONPATH=$(pwd)/build-3-doc \
sphinx-build-3 -b html docs docs/_build/html
%endif

%install
rm -rf $RPM_BUILD_ROOT

%py3_install_pyproject

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc CHANGELOG.rst LICENSE NOTICE README.rst SECURITY.md
%{py3_sitescriptdir}/marshmallow
%{py3_sitescriptdir}/marshmallow-%{version}.dist-info

%if %{with doc}
%files apidocs
%defattr(644,root,root,755)
%doc docs/_build/html/{_modules,_static,examples,extending,*.html,*.js}
%endif
