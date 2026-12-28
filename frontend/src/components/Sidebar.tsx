
import { NavLink } from "react-router-dom";
import {
  LayoutDashboard,
  BriefcaseBusiness,
  BrainCircuit,
  Database,
  ChartNoAxesCombined,
  Settings,
  Command,
  X,
} from "lucide-react";

interface SidebarProps {
  open?: boolean;
  close?: () => void;
}

const navigation = [
  { path: "/", label: "Dashboard", icon: LayoutDashboard, end: true },
  { path: "/offres", label: "Offres", icon: BriefcaseBusiness },
  { path: "/matching", label: "AI Matching", icon: BrainCircuit },
  { path: "/sources", label: "Sources", icon: Database },
  { path: "/analytics", label: "Analytics", icon: ChartNoAxesCombined },
];

export default function Sidebar({ open = false, close = () => {} }: SidebarProps) {
  return (
    <>
      {open && (
        <button className="mobile-scrim" onClick={close} aria-label="Fermer le menu" />
      )}

      <aside className={`sidebar ${open ? "sidebar-open" : ""}`}>
        <div className="brand">
          <div className="brand-mark">
            <Command size={21} />
          </div>

          <div>
            <div className="brand-name">Stage<span>PFE</span></div>
            <div className="brand-caption">MONITOR</div>
          </div>

          <button className="sidebar-close" onClick={close}>
            <X size={18} />
          </button>
        </div>

        <div className="workspace">
          <div className="workspace-icon">
            <BriefcaseBusiness size={16} />
          </div>
          <div className="workspace-copy">
            <strong>Mon espace</strong>
            <span>Veille Maroc</span>
          </div>
        </div>

        <div className="nav-label">ESPACE DE TRAVAIL</div>

        <nav className="nav-list">
          {navigation.map(({ path, label, icon: Icon, end }) => (
            <NavLink
              key={path}
              to={path}
              end={end}
              onClick={close}
              className={({ isActive }) =>
                `nav-link ${isActive ? "active" : ""}`
              }
            >
              <Icon size={18} />
              <span>{label}</span>
            </NavLink>
          ))}
        </nav>

        <div className="sidebar-bottom">
          <div className="nav-label">PRÉFÉRENCES</div>

          <NavLink
            to="/settings"
            onClick={close}
            className={({ isActive }) =>
              `nav-link ${isActive ? "active" : ""}`
            }
          >
            <Settings size={18} />
            <span>Paramètres</span>
          </NavLink>

          <div className="profile">
            <div className="avatar">MZ</div>
            <div className="profile-copy">
              <strong>Mon profil</strong>
              <span>Candidat informatique</span>
            </div>
          </div>
        </div>
      </aside>
    </>
  );
}
