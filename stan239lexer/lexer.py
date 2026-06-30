import re

from pygments.lexer import RegexLexer, words
from pygments.token import *

class Stan239Lexer(RegexLexer):
    name = "Stan 2.39"
    aliases = ["stan239"]
    filenames = ["*.stan"]

    flags = re.MULTILINE | re.UNICODE

    blocks = (
        "functions",
        "data",
        "transformed data",
        "parameters",
        "transformed parameters",
        "model",
        "generated quantities",
    )

    keywords = (
        "if", "else",
        "for", "in",
        "while",
        "break",
        "continue",
        "return",
        "reject",
        "target",
        "print",
        "profile",
    )

    types = (
        "int",
        "real",
        "complex",
        "vector",
        "row_vector",
        "matrix",
        "complex_vector",
        "complex_row_vector",
        "complex_matrix",
        "array",
        "tuple",
        "simplex",
        "unit_vector",
        "ordered",
        "positive_ordered",
        "corr_matrix",
        "cov_matrix",
        "cholesky_factor_cov",
        "cholesky_factor_corr",
        "offset",
        "multiplier",
    )

    distributions = (
        "normal",
        "std_normal",
        "student_t",
        "cauchy",
        "double_exponential",
        "logistic",
        "gumbel",
        "skew_normal",
        "exponential",
        "gamma",
        "inv_gamma",
        "weibull",
        "frechet",
        "rayleigh",
        "pareto",
        "pareto_type_2",
        "beta",
        "uniform",
        "lognormal",
        "chi_square",
        "scaled_inv_chi_square",
        "bernoulli",
        "binomial",
        "categorical",
        "multinomial",
        "poisson",
        "neg_binomial",
        "neg_binomial_2",
        "geometric",
        "hypergeometric",
        "ordered_logistic",
        "ordered_probit",
        "multi_normal",
        "multi_normal_cholesky",
        "multi_student_t",
        "dirichlet",
        "lkj_corr",
        "lkj_corr_cholesky",
        "wishart",
        "inv_wishart",
    )

    functions = (
        # basic math
        "abs","fabs","sqrt","cbrt","square","inv_square",
        "exp","exp2","log","log2","log10","log1p",
        "pow","inv","inv_sqrt",
        "sin","cos","tan",
        "asin","acos","atan","atan2",
        "sinh","cosh","tanh",
        "erf","erfc",
        "floor","ceil","round","trunc",
        "fmin","fmax",
        "fdim","fmod",

        # reductions
        "sum","prod","mean",
        "variance","sd",
        "min","max",

        # matrix
        "transpose",
        "inverse",
        "determinant",
        "trace",
        "diag_matrix",
        "diag_pre_multiply",
        "diag_post_multiply",
        "eigenvalues_sym",
        "eigenvectors_sym",
        "qr_Q",
        "qr_R",
        "cholesky_decompose",
        "tcrossprod",
        "crossprod",

        # arrays
        "append_array",
        "sort_asc",
        "sort_desc",
        "reverse",

        # vectors
        "dot_product",
        "crossprod",
        "columns_dot_product",
        "rows_dot_product",

        # transforms
        "softmax",
        "log_softmax",
        "inv_logit",
        "logit",
        "Phi",
        "Phi_approx",
        "inv_Phi",
        "log_sum_exp",
        
        # Transforms for constrained vectors
        "ordered_constrain",
        "ordered_jacobian",
        "ordered_unconstrain",
        "positive_ordered_constrain",
        "positive_ordered_jacobian",
        "positive_ordered_unconstrain",
        "simplex_constrain",
        "simplex_jacobian",
        "simplex_unconstrain",
        "sum_to_zero_constrain",
        "sum_to_zero_jacobian",
        "sum_to_zero_unconstrain",
        "unit_vector_constrain",
        "unit_vector_jacobian",
        "unit_vector_unconstrain",
        
        # Transforms for constrained matrices
        "cholesky_factor_corr_constrain",
        "cholesky_factor_corr_jacobian",
        "cholesky_factor_corr_unconstrain",
        "cholesky_factor_cov_constrain",
        "cholesky_factor_cov_jacobian",
        "cholesky_factor_cov_unconstrain",
        "corr_matrix_constrain",
        "corr_matrix_jacobian",
        "corr_matrix_unconstrain",
        "cov_matrix_constrain",
        "cov_matrix_jacobian",
        "cov_matrix_unconstrain",
        "stochastic_column_constrain",
        "stochastic_column_jacobian",
        "stochastic_column_unconstrain",
        "stochastic_row_constrain",
        "stochastic_row_jacobian",
        "stochastic_row_unconstrain",

        # probability helpers
        "categorical_logit",
        "bernoulli_logit",
        "binomial_logit",

        # utility
        "dims",
        "size",
        "rows",
        "cols",
        "num_elements",
        "rep_vector",
        "rep_row_vector",
        "rep_matrix",
        "rep_array",

        # RNG helpers
        "uniform_rng",
        "normal_rng",
        "bernoulli_rng",
        "poisson_rng",
        
        # solvers and integrators
        "integrate_1d"
    )

    tokens = {
        "root": [
            (r"//.*?$", Comment.Single),
            (r"/\*", Comment.Multiline, "comment"),

            (r'"([^"\\]|\\.)*"', String),

            (words(blocks, suffix=r"\b"), Keyword.Namespace),

            (words(keywords, suffix=r"\b"), Keyword),

            (words(types, suffix=r"\b"), Keyword.Type),

            (
                words(distributions, suffix=r"(_lpdf|_lpmf|_lcdf|_lccdf|_rng)?\b"),
                Name.Function
            ),

            (words(functions, suffix=r"\b"), Name.Builtin),

            (r"<\s*(lower|upper)\s*=", Keyword.Pseudo),

            (r"~", Operator),

            (r"\btarget\s*\+=", Operator.Word),

            (r"[+\-*/^%=!<>:&|]+", Operator),

            (r"\b\d+\.\d*([eE][+-]?\d+)?\b", Number.Float),
            (r"\b\d+[eE][+-]?\d+\b", Number.Float),
            (r"\b\d+\b", Number.Integer),

            (r"[A-Za-z_][A-Za-z0-9_]*", Name),

            (r"[{}()\[\],.;]", Punctuation),

            (r"\s+", Text),
        ],

        "comment": [
            (r"[^/*]+", Comment.Multiline),
            (r"/\*", Comment.Multiline, "#push"),
            (r"\*/", Comment.Multiline, "#pop"),
            (r"[/*]", Comment.Multiline),
        ],
    }
    
class CustomLexer(Stan239Lexer):
    pass
  
