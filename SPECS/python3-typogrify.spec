Name:           python3-typogrify
Version:        2.0.7
Release:        1%{?dist}
Summary:        Typographical enhancements for web typography in Python
Summary(ru):    Типографская обработка текста для веб-страниц на Python

License:        BSD-3-Clause AND MIT
URL:            https://pypi.org/project/typogrify/
Source0:        https://files.pythonhosted.org/packages/source/t/typogrify/typogrify-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  python3-devel
BuildRequires:  python3-pip
BuildRequires:  python3-wheel
BuildRequires:  python3-setuptools
BuildRequires:  python3-smartypants

Requires:       python3-smartypants >= 2.0.1

%description
Typogrify provides a set of filters that transform plain text into typographically
improved HTML. It helps apply smart quotes, dashes, ellipses, and other common
typographic conventions to improve readability and appearance of web text.

%description -l ru
Пакет python3-typogrify содержит набор фильтров для улучшения типографики в HTML.
Он автоматически применяет типографские правила (умные кавычки, тире, многоточия
и другие символы), повышая читаемость и эстетичность веб-текста.

%prep
%autosetup -n typogrify-%{version}

%build
# RU: Сборка wheel-пакета для последующей офлайновой установки.
# EN: Build a wheel for subsequent offline installation.
%{python3} -m pip wheel -w dist --no-build-isolation --no-deps --no-cache-dir $PWD

%install
# RU: Установка из локально собранного wheel в корень сборки.
# EN: Install from the locally built wheel into the build root.
%{python3} -m pip install --no-index --find-links=dist --no-cache-dir --no-user --root=%{buildroot} typogrify
if [ -d "%{buildroot}%{python3_sitelib}" ]; then
  find "%{buildroot}%{python3_sitelib}" -type f -name '*.pyc' -delete || :
  find "%{buildroot}%{python3_sitelib}" -type d -name '__pycache__' -prune -exec rm -rf {} + || :
fi

%files
%doc README.rst
%{python3_sitelib}/typogrify*

%changelog
* Fri Jan 09 2026 NiceOS Team <niceos@ncsgp.ru> - 2.0.7-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
