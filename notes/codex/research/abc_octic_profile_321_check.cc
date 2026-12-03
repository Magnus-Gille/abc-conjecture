// Independent exact modular replay of the (3,2,1) jet and Macaulay ranks.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <vector>

namespace {
constexpr unsigned modulus = 257;
constexpr unsigned degree = 19;
constexpr unsigned target = 31;
using Monomial = std::array<unsigned, 3>;
using Matrix = std::vector<std::vector<unsigned>>;

unsigned power(unsigned base, unsigned exponent) {
    unsigned result = 1;
    while (exponent != 0) {
        if (exponent % 2 == 1) result = result * base % modulus;
        base = base * base % modulus;
        exponent /= 2;
    }
    return result;
}

unsigned inverse(unsigned value) {
    if (!value) throw std::runtime_error("zero inverse");
    return power(value, modulus-2);
}

unsigned secant(unsigned zeta, unsigned exponent) {
    const unsigned power_zeta = power(zeta, exponent % 32);
    return 2 * inverse((power_zeta + inverse(power_zeta)) % modulus) % modulus;
}

std::vector<Monomial> weighted_monomials(unsigned limit, Monomial weights) {
    std::vector<Monomial> monomials;
    for (unsigned i = 0; weights[0]*i <= limit; ++i)
        for (unsigned j = 0; weights[0]*i+weights[1]*j <= limit; ++j)
            for (unsigned k = 0; weights[0]*i+weights[1]*j+weights[2]*k <= limit; ++k)
                monomials.push_back({i,j,k});
    return monomials;
}

unsigned total(Monomial monomial) {
    return std::accumulate(monomial.begin(),monomial.end(),0U);
}

std::vector<Monomial> homogeneous(unsigned d) {
    auto monomials = weighted_monomials(d,{1,1,1});
    std::erase_if(monomials,[d](Monomial term) { return total(term) != d; });
    return monomials;
}

std::vector<unsigned> reduce(Matrix& matrix) {
    std::vector<unsigned> pivots;
    if (matrix.empty()) return pivots;
    for (unsigned col = 0; col < matrix.front().size() && pivots.size() < matrix.size(); ++col) {
        const unsigned leading_row = pivots.size();
        unsigned chosen = leading_row;
        while (chosen < matrix.size() && matrix[chosen][col] == 0) ++chosen;
        if (chosen == matrix.size()) continue;
        std::swap(matrix[leading_row],matrix[chosen]);
        auto& lead = matrix[leading_row];
        const unsigned scale = inverse(lead[col]);
        for (unsigned j = col; j < lead.size(); ++j) lead[j] = lead[j]*scale % modulus;
        for (unsigned row = leading_row+1; row < matrix.size(); ++row) {
            auto& current = matrix[row];
            const unsigned factor = current[col];
            if (factor == 0) continue;
            for (unsigned j = col; j < lead.size(); ++j)
                current[j] = (current[j] + modulus*modulus - factor*lead[j]) % modulus;
        }
        pivots.push_back(col);
    }
    return pivots;
}

Matrix nullspace(const Matrix& echelon,const std::vector<unsigned>& pivots) {
    Matrix basis;
    const unsigned columns = echelon.front().size();
    for (unsigned free = 0; free < columns; ++free) {
        if (std::binary_search(pivots.begin(),pivots.end(),free)) continue;
        std::vector<unsigned> vector(columns,0);
        vector[free] = 1;
        for (unsigned row = pivots.size(); row-- > 0;) {
            const unsigned pivot = pivots[row];
            unsigned dot = 0;
            for (unsigned col = pivot+1; col < columns; ++col) dot += vector[col]*echelon[row][col];
            vector[pivot] = (modulus - dot % modulus) % modulus;
        }
        basis.push_back(std::move(vector));
    }
    return basis;
}

unsigned index(Monomial term) {
    unsigned encoded = 0;
    for (unsigned exponent : term) encoded = (target+1)*encoded+exponent;
    return encoded;
}

Matrix jets(unsigned zeta,Monomial labels,const std::vector<Monomial>& terms) {
    std::array<std::array<unsigned,degree+1>,degree+1> binom{};
    binom[0][0] = 1;
    for (unsigned d = 1; d <= degree; ++d) {
        binom[d][0] = 1;
        for (unsigned j = 1; j <= d; ++j) binom[d][j] = binom[d-1][j]+binom[d-1][j-1];
    }
    Matrix matrix;
    for (unsigned automorphism : {1U,3U,5U,7U}) {
        const auto orders = weighted_monomials(16,{3,2,1});
        std::array<unsigned,3> coordinates{};
        for (unsigned i = 0; i < 3; ++i) coordinates[i] = secant(zeta,automorphism*labels[i]);
        for (Monomial derivative : orders) {
            std::vector<unsigned> row;
            for (Monomial term : terms) {
                unsigned entry = 1;
                for (unsigned i = 0; i < 3; ++i) {
                    if (term[i] < derivative[i]) { entry = 0; break; }
                    entry = entry * (binom[term[i]][derivative[i]] % modulus) % modulus;
                    entry = entry * power(coordinates[i],term[i]-derivative[i]) % modulus;
                }
                row.push_back(entry);
            }
            matrix.push_back(std::move(row));
        }
    }
    return matrix;
}

Matrix macaulay(const Matrix& basis,const std::vector<Monomial>& terms) {
    const auto columns = homogeneous(target);
    std::vector<int> lookup((target+1)*(target+1)*(target+1),-1);
    for (unsigned i = 0; i < columns.size(); ++i) lookup[index(columns[i])] = i;
    Matrix matrix;
    for (Monomial multiplier : homogeneous(target-degree)) {
        for (const auto& polynomial : basis) {
            std::vector<unsigned> row(columns.size(),0);
            for (unsigned i = 0; i < terms.size(); ++i) {
                if (total(terms[i]) != degree) continue;
                Monomial combined = terms[i];
                for (unsigned j = 0; j < 3; ++j) combined[j] += multiplier[j];
                const int col = lookup[index(combined)];
                if (col < 0) throw std::runtime_error("missing Macaulay column");
                row[col] = polynomial[i];
            }
            matrix.push_back(std::move(row));
        }
    }
    return matrix;
}
}

int main() {
    unsigned zeta = 2;
    while (power(zeta,16) != modulus-1 || power(zeta,32) != 1) ++zeta;
    auto monomials = weighted_monomials(degree,{1,1,1});
    std::erase_if(monomials,[](Monomial term) { return total(term)%2 == 0; });
    for (Monomial labels : {Monomial{1,3,5},Monomial{1,3,7},Monomial{1,5,3},
                            Monomial{1,5,7},Monomial{1,7,3},Monomial{1,7,5}}) {
        auto matrix = jets(zeta,labels,monomials);
        const auto pivots = reduce(matrix);
        if (pivots.size() != 816 || matrix.front().size() != 825) throw std::runtime_error("jet rank");
        const auto basis = nullspace(matrix,pivots);
        auto products = macaulay(basis,monomials);
        const auto product_rank = reduce(products).size();
        if (product_rank != 528) throw std::runtime_error("Macaulay rank");
        std::cout << "label " << labels[1] << "," << labels[2] << ": " << matrix.size() << "x" << matrix.front().size()
                  << " jet rank " << pivots.size() << "; " << products.size() << "x"
                  << products.front().size() << " Macaulay rank " << product_rank << std::endl;
    }
}
