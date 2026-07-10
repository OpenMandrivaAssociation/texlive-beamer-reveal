%global tl_name beamer-reveal
%global tl_revision 78638

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.10
Release:	%{tl_revision}.1
Summary:	Convert beamer slides to reveal.js HTML presentations
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/beamer-contrib/beamer-reveal
License:	lppl1.3
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/beamer-reveal.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/beamer-reveal.doc.r%{tl_revision}.tar.xz
Source2:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/beamer-reveal.source.r%{tl_revision}.tar.xz
BuildArch:	noarch
Requires(pre):	texlive-tlpkg
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
Beamer is a very powerful and convenient document class to create
presentations and slides. However, integrating multimedia in it, is
still a bit of a faff. The (limited) functionality heavily relies on the
availability of acroread. This package allows you to convert your beamer
presentation to the reveal.js framework, rendering your presentation as
an HTML website in your browser. This allows for easy incorporation of
videos, audio fragments, iframe chunks, images and LaTeX animations.

%prep
%setup -q -c -a1 -a2
rm -rf tlpkg
if [ -d RELOC ]; then
	cp -a RELOC/. .
	rm -rf RELOC
fi

%build

%install
mkdir -p %{buildroot}%{_datadir}/texmf-dist
# Flat tlnet layout: tex/ doc/ source/ fonts/ ... -> texmf-dist/
if [ -d texmf-dist ]; then
	cp -a texmf-dist/. %{buildroot}%{_datadir}/texmf-dist/
elif [ -d texmf ]; then
	mkdir -p %{buildroot}%{_datadir}/texmf
	cp -a texmf/. %{buildroot}%{_datadir}/texmf/
else
	for d in * .[!.]* ..?*; do
		[ -e "$d" ] || continue
		case "$d" in tlpkg|RELOC) continue ;; esac
		cp -a "$d" %{buildroot}%{_datadir}/texmf-dist/
	done
fi
rm -rf %{buildroot}%{_datadir}/texmf-dist/tlpkg

%files
%dir %{_datadir}/texmf-dist
%dir %{_datadir}/texmf-dist/doc
%dir %{_datadir}/texmf-dist/source
%dir %{_datadir}/texmf-dist/tex
%dir %{_datadir}/texmf-dist/doc/latex
%dir %{_datadir}/texmf-dist/source/latex
%dir %{_datadir}/texmf-dist/tex/latex
%dir %{_datadir}/texmf-dist/doc/latex/beamer-reveal
%dir %{_datadir}/texmf-dist/source/latex/beamer-reveal
%dir %{_datadir}/texmf-dist/tex/latex/beamer-reveal
%dir %{_datadir}/texmf-dist/doc/latex/beamer-reveal/Media
%doc %{_datadir}/texmf-dist/doc/latex/beamer-reveal/Media/beamer-reveal-AnimatedPendulum.gif
%doc %{_datadir}/texmf-dist/doc/latex/beamer-reveal/Media/beamer-reveal-AudioSample.ogg
%doc %{_datadir}/texmf-dist/doc/latex/beamer-reveal/Media/beamer-reveal-PCB.html
%doc %{_datadir}/texmf-dist/doc/latex/beamer-reveal/Media/beamer-reveal-WiresTp.png
%doc %{_datadir}/texmf-dist/doc/latex/beamer-reveal/Media/beamer-reveal-testvideo.mp4
%doc %{_datadir}/texmf-dist/doc/latex/beamer-reveal/README.md
%doc %{_datadir}/texmf-dist/doc/latex/beamer-reveal/beamer-reveal-example.pdf
%doc %{_datadir}/texmf-dist/doc/latex/beamer-reveal/beamer-reveal-example.tex
%doc %{_datadir}/texmf-dist/doc/latex/beamer-reveal/beamer-reveal.pdf
%doc %{_datadir}/texmf-dist/source/latex/beamer-reveal/beamer-reveal.dtx
%doc %{_datadir}/texmf-dist/source/latex/beamer-reveal/beamer-reveal.ins
%{_datadir}/texmf-dist/tex/latex/beamer-reveal/beamer-reveal.sty
