Name:		python-inflection
Version:	0.5.1
Release:	1
Summary:	A port of Ruby on Rails inflector to Python
License:	MIT
Group:		Development/Python
URL:		https://github.com/jpvanhal/inflection
Source0:	inflection-0.5.1.tar.gz
BuildArch:	noarch
BuildSystem:	python
BuildRequires:	python
BuildRequires:	pkgconfig(python)
BuildRequires:	python%{pyver}dist(pip)
BuildRequires:	python%{pyver}dist(setuptools)
BuildRequires:	python%{pyver}dist(wheel)


%description
A port of Ruby on Rails inflector to Python.

%prep
%setup -q -n inflection-0.5.1

%files
%license LICENSE
%doc README.rst
%{python_sitelib}/inflection
%{python_sitelib}/inflection-%{version}-py%{pyver}.egg-info
