<?php
/**
 * Plugin Name: Matrismile, contenu de démonstration
 * Description: Crée la page d'accueil de la proposition choisie et les pages du menu (vides) pour la présentation dans WordPress Playground.
 * Version: 0.2.0
 * Author: Reuniweb Marketing
 * License: GPL-2.0-or-later
 *
 * @package Matrismile
 */

defined( 'ABSPATH' ) || exit;

/**
 * Pages du site réel (fichier « Structure et textes du site »).
 * Seule l'accueil est maquettée ; les autres pages existent pour que le menu fonctionne.
 */
function matrismile_demo_pages() {
	return array(
		array( 'equipe', 'Équipe', '' ),
		array( 'soins', 'Soins', '' ),
		array( 'esthetique-dentaire', 'Soins esthétiques', 'soins' ),
		array( 'protheses-fixes', 'Prothèses fixes', 'soins' ),
		array( 'protheses-amovibles', 'Prothèses amovibles', 'soins' ),
		array( 'implants-dentaires', 'Implantologie', 'soins' ),
		array( 'parodontologie', 'Parodontologie', 'soins' ),
		array( 'endodontie', 'Endodontie', 'soins' ),
		array( 'equipements', 'Équipements', '' ),
		array( 'nouveaux-patients', 'Nouveaux patients, honoraires et remboursements', '' ),
		array( 'urgences-dentaires', 'Urgences dentaires', '' ),
		array( 'contact', 'Contact et accès', '' ),
		array( 'mentions-legales', 'Mentions légales', '' ),
		array( 'confidentialite', 'Politique de confidentialité', '' ),
	);
}

/** Installe le contenu. Appelé par le blueprint, ou à l'activation. */
function matrismile_demo_installer( $proposition = null ) {
	$n = $proposition ? (int) $proposition : (int) get_option( 'matrismile_proposition', 1 );
	$n = ( $n >= 1 && $n <= 4 ) ? $n : 1;
	update_option( 'matrismile_proposition', $n );

	// Le contenu contient des icônes SVG (blocs HTML) : sans utilisateur
	// connecté, le filtre kses les supprimerait à l'enregistrement.
	if ( ! get_current_user_id() ) {
		wp_set_current_user( 1 );
	}
	kses_remove_filters();

	$fichier = __DIR__ . "/content/accueil-{$n}.html";
	$contenu = file_exists( $fichier ) ? file_get_contents( $fichier ) : '';
	$accueil = get_page_by_path( 'accueil' );
	$donnees = array(
		'post_title'   => 'Accueil',
		'post_name'    => 'accueil',
		'post_type'    => 'page',
		'post_status'  => 'publish',
		'post_content' => wp_slash( $contenu ),
	);
	if ( $accueil ) {
		$donnees['ID'] = $accueil->ID;
		$id_accueil    = wp_update_post( $donnees );
	} else {
		$id_accueil = wp_insert_post( $donnees );
	}

	$texte = '<!-- wp:paragraph --><p>Cette page fera l\'objet d\'une maquette après le choix de la page d\'accueil. Sa structure et ses textes figurent dans le fichier de validation.</p><!-- /wp:paragraph -->';
	$ids   = array();
	$ordre = 0;
	foreach ( matrismile_demo_pages() as $page ) {
		list( $slug, $titre, $parent ) = $page;
		$chemin  = $parent ? "$parent/$slug" : $slug;
		$existe  = get_page_by_path( $chemin );
		$ids[ $slug ] = $existe ? $existe->ID : wp_insert_post(
			array(
				'post_title'   => $titre,
				'post_name'    => $slug,
				'post_type'    => 'page',
				'post_status'  => 'publish',
				'post_parent'  => $parent ? ( $ids[ $parent ] ?? 0 ) : 0,
				'menu_order'   => ++$ordre,
				'post_content' => $texte,
			)
		);
	}

	update_option( 'show_on_front', 'page' );
	update_option( 'page_on_front', $id_accueil );
	update_option( 'blogname', 'Cabinet dentaire Matrismile' );
	update_option( 'blogdescription', 'Chirurgiens-dentistes à Saint-Denis, La Réunion' );
	update_option( 'blog_public', 0 );
	update_option( 'permalink_structure', '/%postname%/' );
	flush_rewrite_rules();

	// Page d'exemple de WordPress : inutile ici.
	$exemple = get_page_by_path( 'sample-page' );
	if ( $exemple ) {
		wp_delete_post( $exemple->ID, true );
	}
	return $id_accueil;
}
register_activation_hook( __FILE__, 'matrismile_demo_installer' );
